# Unreal Engine project rules

## Baseline

- Every Fab Unreal plugin MUST have a persistent manual test/demo project;
  temporary automation host projects do not count.
- Choose C++ and Blueprint according to requirements, existing architecture,
  designer-facing workflows, performance and maintainability. Prefer native C++
  for reusable systems or demonstrated performance needs; do not prohibit
  Blueprint Event Graphs or rewrite existing assets merely for style.
- Choose Slate, UMG or their combination to fit the editor/game UI and existing
  integration. Do not require a framework migration without concrete benefit.
- Follow the UE coding standard and the C++ Core Guidelines:
  - [Epic C++ Coding Standard for Unreal Engine](https://dev.epicgames.com/documentation/en-us/unreal-engine/epic-cplusplus-coding-standard-for-unreal-engine)
  - [C++ Core Guidelines](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)

## Architecture and design

- Apply global engineering design principles proportionately, including public
  API compatibility. Keep unrelated features separate; introduce interface,
  implementation or test modules only when a real dependency or isolation need
  warrants the additional boundary. Exclude test-only code from shipping builds.
- Strictly separate Runtime vs Editor; Editor dependencies only in Editor
  modules.
- Prefer components over deep inheritance; avoid dynamic-cast heavy designs; use
  UInterface.
- Avoid global state and service-locator patterns; inject dependencies via
  interfaces/factories.
- Choose Gameplay Tags, GAS, UDeveloperSettings and USaveGame when they fit
  the relevant extensibility, gameplay, configuration or persistence needs.
  Namespace cvars and preserve persisted-data compatibility as applicable.

## C++/UE coding practices

- Do not use C++ exceptions.
- Prefer forward declarations and IWYU; include \*.generated.h last.
- Use explicit return types; avoid template/macro overuse.
- Use FName for identifiers, FText for UI, FString for transient text.
- Compare floats with tolerances (e.g., KINDA_SMALL_NUMBER).
- Use GC-visible references for retained strong UObject ownership (normally
  `UPROPERTY` with `TObjectPtr`), and lifetime-appropriate weak, soft or other
  supported object references. Use ownership-appropriate smart pointers for
  non-UObjects. Raw pointers are acceptable for bounded non-owning use with
  guaranteed lifetime; never rely on them to keep a UObject alive.
- Create UObjects with NewObject/CreateDefaultSubobject, not direct
  constructors.
- Avoid GWorld/GEngine direct access; use GetWorld/WorldContext.

## Error handling and logging

- Use checkf only for fatal invariants; use ensureMsgf for recoverable
  anomalies.
- Log errors/warnings and return early; do not use LogTemp.
- Define module-specific log categories; keep logging appropriate for Shipping.
- Failure logs must include actionable context (e.g., url/path/status).
  Debug-only noise goes to `VeryVerbose`.

## Networking and security

- Server authoritative: validate client inputs; do not trust client state.
- Select RPC reliability and replication conditions for the actual contract;
  use FastArray or dormancy optimizations where justified by measured needs.
- Never ship secrets to clients; store keys in secure storage; gate dev-only
  features in editor/shipping guards.

## Performance and async

- Minimize Tick; prefer timers/delegates; avoid blocking I/O on the game thread.
- Profile material hot paths with Unreal Insights or existing profiling tools
  before adding allocation or replication optimizations.
- Use asset references and loading mechanisms appropriate to asset lifetime,
  cooking and loading requirements; avoid brittle hardcoded paths.
- Prefer Enhanced Input for new input systems where applicable; preserve existing
  supported mappings unless migration is needed.
- Choose native async APIs, Tasks, delegates or an established coroutine
  dependency by the operation's requirements. Preserve existing UE5Coro
  integrations; introduce the dependency only for a concrete need. Respect
  UObject lifetime/thread-safety contracts; marshal game-thread-only work back.
- Avoid synchronous subprocess execution (e.g., `FPlatformProcess::ExecProcess`)
  in gameplay/async paths; prefer UE-native APIs (e.g., `FHttpModule`) and keep
  the game thread responsive.
- When dynamically creating components/layers and binding delegates, ensure
  teardown runs on all failure paths and on EndPlay/cancel.

## Build and tests

- Use the repository's canonical build/test workflow and the target Engine
  version. Reuse UnrealBuildRunTestScript where configured; otherwise use
  supported Unreal build/test commands or the existing plugin workflow. For Fab
  releases, use `fab-unreal-publishing` and `fab-plugin-release-tools`.
- Select automation, functional, editor, packaged or other applicable tests
  by the changed behavior and risk. Preserve all required repository gates;
  verify the intended compiled/runtime behavior and record reproducible issues.
- Tests should avoid Engine internal/private headers/APIs; prefer public `U*`
  APIs. If internals are unavoidable, isolate and document why.
