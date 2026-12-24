param(
    [switch]$ComposeCompatibilityOnly
)

$ErrorActionPreference = 'Stop'

# Use the explicitly activated authoring environment. This script never installs Python packages.
$env:PYTHONDONTWRITEBYTECODE = '1'
$pythonCommand = Get-Command python -ErrorAction Stop
$doorstopCommand = Get-Command doorstop -ErrorAction Stop

Write-Host 'Checking generated rule and rationale module projections and checksum manifest.'
& $pythonCommand.Source -B tools/publish_question_requirements.py --check
if ($LASTEXITCODE -ne 0) {
    Write-Host "All-module Doorstop projection check failed with exit code $LASTEXITCODE."
    exit $LASTEXITCODE
}

Write-Host 'Running strict Doorstop validation.'
& $doorstopCommand.Source -e -j . -F
if ($LASTEXITCODE -ne 0) {
    Write-Host "Doorstop validation failed with exit code $LASTEXITCODE."
    exit $LASTEXITCODE
}

Write-Host 'Running all-module Doorstop projection tests.'
& $pythonCommand.Source -B -m unittest discover -s tests -p 'test_rule_projection.py' -v
if ($LASTEXITCODE -ne 0) {
    Write-Host "All-module Doorstop projection tests failed with exit code $LASTEXITCODE."
    exit $LASTEXITCODE
}

Write-Host 'Running Node regression tests.'
node --test `
    tests/verify-global-rules.test.mjs

if ($LASTEXITCODE -ne 0) {
    Write-Host "Node regression tests failed with exit code $LASTEXITCODE."
    exit $LASTEXITCODE
}

if (-not $ComposeCompatibilityOnly) {
    Write-Host 'Running pinned Markdown lint.'
    npx --yes markdownlint-cli@0.49.1 `
        'rules/**/*.md' `
        README.md `
        --ignore 'rules/global/**/*.md' node_modules

    if ($LASTEXITCODE -ne 0) {
        Write-Host "Markdown lint failed with exit code $LASTEXITCODE."
        exit $LASTEXITCODE
    }
    # Global generated rules use compact prose to reduce agent context tokens.
    npx --yes markdownlint-cli@0.49.1 'rules/global/**/*.md' --disable MD013
    if ($LASTEXITCODE -ne 0) {
        Write-Host "Global Markdown lint failed with exit code $LASTEXITCODE."
        exit $LASTEXITCODE
    }
}

Write-Host 'Checking generated instruction freshness.'
compose-agentsmd check --refresh --quiet

if ($LASTEXITCODE -ne 0) {
    $checkExitCode = $LASTEXITCODE
    Write-Host "Generated instruction freshness check failed with exit code $checkExitCode. Details:"
    $composeCommand = Get-Command compose-agentsmd -ErrorAction Stop
    $composePackagePath = Join-Path (Split-Path -Parent $composeCommand.Source) 'node_modules/compose-agentsmd'
    Write-Host "Resolved compose-agentsmd shim: $($composeCommand.Source)"
    if (Test-Path -LiteralPath $composePackagePath) {
        $composePackage = Get-Item -Force -LiteralPath $composePackagePath
        Write-Host "Resolved compose-agentsmd package: $($composePackage.Target)"
    }
    compose-agentsmd check --refresh
    exit $checkExitCode
}
