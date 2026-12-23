# Changelog

All notable changes to `simaptic-pack-bof-trustedsec-sa` are documented here, in the
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) format. Versions follow
[semver](https://semver.org): patch for a module fix, minor for a new module or
option, major for a removed or renamed module or a removed option.

## [1.1.1]

### Fixed

- Rename `empire.server` imports to `simaptic.server` and fix `context.agent_language` → `context.beacon_language` in all 20 custom-generate modules.
- Pin CI to `simaptic-pack-ci` and rename workflow inputs.

## [1.1.0]

### Fixed

- `netview` no longer crashes the agent: it now sends the domain argument the BOF reads, through a new optional `Domain` option (empty means the current domain).
- `tasklist` now passes the BOF a WMI namespace (`\\<server>\root\cimv2`) built from `Server` instead of the bare host name, which failed with `0x8004100e`.
- `enum_filter_driver` now defaults `Computer` to empty for the local machine; the old `.` default made `RegConnectRegistryA` fail with error 53.

## [1.0.1]

### Changed

- Depends on the `csharp-core` pack (`>=1.1.0`), which ships the RunCOFF loader the .NET agent runs BOF tasks through.

## [1.0.0]

### Added

- Initial release: the `bof-trustedsec-sa` modules, split from Empire core.
