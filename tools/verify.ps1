param(
    [switch]$ComposeCompatibilityOnly
)

$ErrorActionPreference = 'Stop'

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
        --ignore node_modules

    if ($LASTEXITCODE -ne 0) {
        Write-Host "Markdown lint failed with exit code $LASTEXITCODE."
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
