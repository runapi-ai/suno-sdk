# Changelog

## [python/v0.8.0](https://github.com/runapi-ai/suno-sdk/releases/tag/python%2Fv0.8.0) - 2026-12-01

### Breaking
- Require Python 3.10 or newer.
  Migration: Upgrade the Python runtime to 3.10 or newer before installing or upgrading this package.

### Added
- Add Suno Speech generation from a description or an exact script with asynchronous task retrieval.

### Changed
- Make the Suno add-samples start_seconds argument optional and default it to 0 seconds.
- Remove retired Suno v4/v4.5/v5/v5.5 model enum values from Suno SDK types and unify defaults and examples on `suno-v6` (`suno-v6`, `suno-v6-mini`, `suno-v6-wild`).

## [js/v0.7.0](https://github.com/runapi-ai/suno-sdk/releases/tag/js%2Fv0.7.0), [go/v0.7.0](https://github.com/runapi-ai/suno-sdk/releases/tag/go%2Fv0.7.0) - 2026-12-01

### Added
- Add Suno Speech generation from a description or an exact script with asynchronous task retrieval.

### Changed
- Make the Suno add-samples start_seconds argument optional and default it to 0 seconds.
- Remove retired Suno v4/v4.5/v5/v5.5 model enum values from Suno SDK types and unify defaults and examples on `suno-v6` (`suno-v6`, `suno-v6-mini`, `suno-v6-wild`).

## [ruby/v0.7.0](https://github.com/runapi-ai/suno-sdk/releases/tag/ruby%2Fv0.7.0), [java/v0.6.0](https://github.com/runapi-ai/suno-sdk/releases/tag/java%2Fv0.6.0) - 2026-12-01

### Added
- Add Suno Speech generation from a description or an exact script with asynchronous task retrieval.

### Changed
- Remove retired Suno v4/v4.5/v5/v5.5 model enum values from Suno SDK types and unify defaults and examples on `suno-v6` (`suno-v6`, `suno-v6-mini`, `suno-v6-wild`).


## [python/v0.7.0](https://github.com/runapi-ai/suno-sdk/releases/tag/python%2Fv0.7.0) - 2026-11-04

### Breaking
- Require Python 3.10 or newer.
  Migration: Upgrade the Python runtime to 3.10 or newer before installing or upgrading this package.


## [js/v0.6.1](https://github.com/runapi-ai/suno-sdk/releases/tag/js%2Fv0.6.1) - 2026-10-28

### Changed
- Update development test tooling to Vitest 3 with Vite 6.
- Update development test tooling to Vitest 4.1.11 with Vite 6.4.4.


## [js/v0.6.0](https://github.com/runapi-ai/suno-sdk/releases/tag/js%2Fv0.6.0), [ruby/v0.6.0](https://github.com/runapi-ai/suno-sdk/releases/tag/ruby%2Fv0.6.0), [go/v0.6.0](https://github.com/runapi-ai/suno-sdk/releases/tag/go%2Fv0.6.0), [python/v0.6.0](https://github.com/runapi-ai/suno-sdk/releases/tag/python%2Fv0.6.0), [java/v0.5.0](https://github.com/runapi-ai/suno-sdk/releases/tag/java%2Fv0.5.0) - 2026-09-30

### Changed
- Send request parameters to the service without local validation. Model ids and parameter values the service supports work without an SDK upgrade; static types and enum constants remain for completion.
  Migration: Invalid parameters now fail with the validation error built from the service's 400 response, including its status and message, instead of a validation error raised locally before the request. The error type is unchanged: `ValidationError` in JavaScript, Python, and Ruby, `ValidationException` in Java and PHP, and `ErrValidation` in Go.


## [js/v0.5.1](https://github.com/runapi-ai/suno-sdk/releases/tag/js%2Fv0.5.1), [ruby/v0.5.1](https://github.com/runapi-ai/suno-sdk/releases/tag/ruby%2Fv0.5.1), [go/v0.5.1](https://github.com/runapi-ai/suno-sdk/releases/tag/go%2Fv0.5.1), [python/v0.5.1](https://github.com/runapi-ai/suno-sdk/releases/tag/python%2Fv0.5.1) - 2026-09-29

### Fixed
- generate_lyrics prompt and every negative_tags field accept at most 200 characters; longer values are rejected client-side instead of failing after submission.


## [js/v0.5.0](https://github.com/runapi-ai/suno-sdk/releases/tag/js%2Fv0.5.0), [ruby/v0.5.0](https://github.com/runapi-ai/suno-sdk/releases/tag/ruby%2Fv0.5.0), [go/v0.5.0](https://github.com/runapi-ai/suno-sdk/releases/tag/go%2Fv0.5.0), [python/v0.5.0](https://github.com/runapi-ai/suno-sdk/releases/tag/python%2Fv0.5.0), [java/v0.4.0](https://github.com/runapi-ai/suno-sdk/releases/tag/java%2Fv0.4.0) - 2026-09-28

### Added
- Return usage.cost as a float USD amount on completed async Task query and webhook envelopes.
- Accept an optional variation_category (subtle, normal, high) on remaster_audio for suno-v5 and suno-v5.5 targets; the server defaults to normal.

### Changed
- remaster_audio's model now selects the target render model; any completed Suno song, from any model version, is accepted as the source.
  Migration: Stop matching the remaster model to the source song's model. Pick a supported target model and pass the source task and audio ids as before.
- generate_artwork accepts only completed music generation tasks (text_to_music) as its source; extend or upload tasks are rejected with a clear error.

### Removed
- Remove the public Task billing object from Task envelopes.
  Migration: Read usage.cost on completed Task envelopes. Create, processing, and failed envelopes omit usage.


## [js/v0.4.6](https://github.com/runapi-ai/suno-sdk/releases/tag/js%2Fv0.4.6), [ruby/v0.4.4](https://github.com/runapi-ai/suno-sdk/releases/tag/ruby%2Fv0.4.4), [go/v0.4.5](https://github.com/runapi-ai/suno-sdk/releases/tag/go%2Fv0.4.5), [python/v0.4.4](https://github.com/runapi-ai/suno-sdk/releases/tag/python%2Fv0.4.4) - 2026-09-16

### Added
- Add Suno V6 model variants and supported operations to generated SDK contracts.
- Add persona, voice, style-expansion, timestamped-lyrics, audio-export, music-visualization, and music-from-sample resources with typed resource handles, task result types, and resource provenance billing.

### Changed
- Support the canonical voice_id request field for same-channel Suno v5.5 music generation while retaining legacy Persona inputs.

### Deprecated
- Deprecate generate-persona, generate-voice, check-voice, boost-style, get-timestamped-lyrics, convert-audio, visualize-music, and add-samples.
  Replacement: Migrate to personas, voices, style-expansions, timestamped-lyrics, audio-exports, music-visualizations, and music-from-sample; the replacement resources preserve resumable RunAPI handles.

## [java/v0.3.3](https://github.com/runapi-ai/suno-sdk/releases/tag/java%2Fv0.3.3) - 2026-09-16

### Added
- Add persona, voice, style-expansion, timestamped-lyrics, audio-export, music-visualization, and music-from-sample resources with typed resource handles, task result types, and resource provenance billing.

### Changed
- Support the canonical voice_id request field for same-channel Suno v5.5 music generation while retaining legacy Persona inputs.

### Deprecated
- Deprecate generate-persona, generate-voice, check-voice, boost-style, get-timestamped-lyrics, convert-audio, visualize-music, and add-samples.
  Replacement: Migrate to personas, voices, style-expansions, timestamped-lyrics, audio-exports, music-visualizations, and music-from-sample; the replacement resources preserve resumable RunAPI handles.


## [js/v0.4.5](https://github.com/runapi-ai/suno-sdk/releases/tag/js%2Fv0.4.5) - 2026-09-09

### Added
- Allow Style Persona IDs in auto-lyrics requests for text-to-music, cover-audio, and create-mashup operations.


## [js/v0.4.4](https://github.com/runapi-ai/suno-sdk/releases/tag/js%2Fv0.4.4), [go/v0.4.4](https://github.com/runapi-ai/suno-sdk/releases/tag/go%2Fv0.4.4), [java/v0.3.2](https://github.com/runapi-ai/suno-sdk/releases/tag/java%2Fv0.3.2) - 2026-09-07

### Fixed
- Add optional prompt input for Suno add samples requests.


## [js/v0.4.3](https://github.com/runapi-ai/suno-sdk/releases/tag/js%2Fv0.4.3), [ruby/v0.4.3](https://github.com/runapi-ai/suno-sdk/releases/tag/ruby%2Fv0.4.3), [go/v0.4.3](https://github.com/runapi-ai/suno-sdk/releases/tag/go%2Fv0.4.3), [python/v0.4.3](https://github.com/runapi-ai/suno-sdk/releases/tag/python%2Fv0.4.3) - 2026-09-04

### Changed
- Add length limits for prompt, lyrics, style, title and range limits for style_weight, weirdness_constraint, audio_weight across Suno endpoints.


## [js/v0.4.2](https://github.com/runapi-ai/suno-sdk/releases/tag/js%2Fv0.4.2), [ruby/v0.4.2](https://github.com/runapi-ai/suno-sdk/releases/tag/ruby%2Fv0.4.2), [go/v0.4.2](https://github.com/runapi-ai/suno-sdk/releases/tag/go%2Fv0.4.2), [python/v0.4.2](https://github.com/runapi-ai/suno-sdk/releases/tag/python%2Fv0.4.2) - 2026-08-18

### Fixed
- Reject text-to-music auto_lyrics prompts longer than 3000 characters before creating a task.


## [js/v0.4.1](https://github.com/runapi-ai/suno-sdk/releases/tag/js%2Fv0.4.1), [ruby/v0.4.1](https://github.com/runapi-ai/suno-sdk/releases/tag/ruby%2Fv0.4.1), [go/v0.4.1](https://github.com/runapi-ai/suno-sdk/releases/tag/go%2Fv0.4.1), [python/v0.4.1](https://github.com/runapi-ai/suno-sdk/releases/tag/python%2Fv0.4.1), [java/v0.3.1](https://github.com/runapi-ai/suno-sdk/releases/tag/java%2Fv0.3.1) - 2026-08-14

### Fixed
- Require replace-section windows to be at least 10 seconds without applying the removed 60-second maximum.


## [js/v0.4.0](https://github.com/runapi-ai/suno-sdk/releases/tag/js%2Fv0.4.0), [ruby/v0.4.0](https://github.com/runapi-ai/suno-sdk/releases/tag/ruby%2Fv0.4.0), [go/v0.4.0](https://github.com/runapi-ai/suno-sdk/releases/tag/go%2Fv0.4.0), [python/v0.4.0](https://github.com/runapi-ai/suno-sdk/releases/tag/python%2Fv0.4.0), [java/v0.3.0](https://github.com/runapi-ai/suno-sdk/releases/tag/java%2Fv0.3.0) - 2026-08-10

### Added
- Add music inspiration from one to four caller-supplied audio URLs.


## [js/v0.3.4](https://github.com/runapi-ai/suno-sdk/releases/tag/js%2Fv0.3.4), [ruby/v0.3.4](https://github.com/runapi-ai/suno-sdk/releases/tag/ruby%2Fv0.3.4), [go/v0.3.4](https://github.com/runapi-ai/suno-sdk/releases/tag/go%2Fv0.3.4), [python/v0.3.3](https://github.com/runapi-ai/suno-sdk/releases/tag/python%2Fv0.3.3) - 2026-08-07

### Fixed
- Validate the 10 to 360 second custom duration range and reject controls that the selected vocal mode or model cannot honor.


## [js/v0.3.3](https://github.com/runapi-ai/suno-sdk/releases/tag/js%2Fv0.3.3), [ruby/v0.3.3](https://github.com/runapi-ai/suno-sdk/releases/tag/ruby%2Fv0.3.3), [go/v0.3.3](https://github.com/runapi-ai/suno-sdk/releases/tag/go%2Fv0.3.3), [python/v0.3.2](https://github.com/runapi-ai/suno-sdk/releases/tag/python%2Fv0.3.2), [java/v0.2.2](https://github.com/runapi-ai/suno-sdk/releases/tag/java%2Fv0.2.2) - 2026-08-06

### Added
- Add typed clients for stitching audio, remastering audio, and adding samples from a selected time range.


## [js/v0.3.2](https://github.com/runapi-ai/suno-sdk/releases/tag/js%2Fv0.3.2), [ruby/v0.3.2](https://github.com/runapi-ai/suno-sdk/releases/tag/ruby%2Fv0.3.2), [go/v0.3.2](https://github.com/runapi-ai/suno-sdk/releases/tag/go%2Fv0.3.2), [python/v0.3.1](https://github.com/runapi-ai/suno-sdk/releases/tag/python%2Fv0.3.1), [java/v0.2.1](https://github.com/runapi-ai/suno-sdk/releases/tag/java%2Fv0.2.1) - 2026-07-28

### Fixed
- Validate required utility and audio request fields before sending requests.


## [go/v0.3.1](https://github.com/runapi-ai/suno-sdk/releases/tag/go%2Fv0.3.1) - 2026-07-28

### Added
- Expose persisted billing facts on task responses.

## [js/v0.3.1](https://github.com/runapi-ai/suno-sdk/releases/tag/js%2Fv0.3.1), [ruby/v0.3.1](https://github.com/runapi-ai/suno-sdk/releases/tag/ruby%2Fv0.3.1) - 2026-07-28

### Added
- Type task billing facts on task-backed responses.


## [python/v0.3.0](https://github.com/runapi-ai/suno-sdk/releases/tag/python%2Fv0.3.0) - 2026-07-24

### Added
- Expose shared Files, Account, and Pricing resources plus typed Task Billing Facts through the Provider Client.


## [js/v0.3.0](https://github.com/runapi-ai/suno-sdk/releases/tag/js%2Fv0.3.0), [ruby/v0.3.0](https://github.com/runapi-ai/suno-sdk/releases/tag/ruby%2Fv0.3.0), [go/v0.3.0](https://github.com/runapi-ai/suno-sdk/releases/tag/go%2Fv0.3.0), [python/v0.2.0](https://github.com/runapi-ai/suno-sdk/releases/tag/python%2Fv0.2.0), [java/v0.2.0](https://github.com/runapi-ai/suno-sdk/releases/tag/java%2Fv0.2.0) - 2026-07-21

### Added
- Add lyrics generation queries and lyric blending with typed request and response models.


## [js/v0.2.10](https://github.com/runapi-ai/suno-sdk/releases/tag/js%2Fv0.2.10), [ruby/v0.2.10](https://github.com/runapi-ai/suno-sdk/releases/tag/ruby%2Fv0.2.10), [go/v0.2.10](https://github.com/runapi-ai/suno-sdk/releases/tag/go%2Fv0.2.10), [python/v0.1.3](https://github.com/runapi-ai/suno-sdk/releases/tag/python%2Fv0.1.3) - 2026-07-20

### Changed
- Validate that Suno mashup requests contain exactly 2 upload URLs.


## [js/v0.2.9](https://github.com/runapi-ai/suno-sdk/releases/tag/js%2Fv0.2.9), [ruby/v0.2.9](https://github.com/runapi-ai/suno-sdk/releases/tag/ruby%2Fv0.2.9), [go/v0.2.9](https://github.com/runapi-ai/suno-sdk/releases/tag/go%2Fv0.2.9), [python/v0.1.2](https://github.com/runapi-ai/suno-sdk/releases/tag/python%2Fv0.1.2), [java/v0.1.3](https://github.com/runapi-ai/suno-sdk/releases/tag/java%2Fv0.1.3) - 2026-07-20

### Added
- Add advanced stem separation parameters, validation, and typed completed response models.


## [js/v0.2.8](https://github.com/runapi-ai/suno-sdk/releases/tag/js%2Fv0.2.8), [ruby/v0.2.8](https://github.com/runapi-ai/suno-sdk/releases/tag/ruby%2Fv0.2.8), [go/v0.2.8](https://github.com/runapi-ai/suno-sdk/releases/tag/go%2Fv0.2.8), [python/v0.1.1](https://github.com/runapi-ai/suno-sdk/releases/tag/python%2Fv0.1.1), [java/v0.1.2](https://github.com/runapi-ai/suno-sdk/releases/tag/java%2Fv0.1.2) - 2026-07-08

### Changed
- Refresh Suno replace-section input validation for current RunAPI inputs.

## [java/v0.1.1](https://github.com/runapi-ai/suno-sdk/releases/tag/java%2Fv0.1.1) - 2026-06-25

### Fixed
- Fixed Java retry handling for Retry-After response headers.
- Fixed Java contract validation for action-level conditional rules.
- Refreshed Java SDK metadata for v0.1.1.

## [java/v0.1.0](https://github.com/runapi-ai/suno-sdk/releases/tag/java%2Fv0.1.0) - 2026-06-24

### Added
- Publish `ai.runapi:runapi-suno` for Java SDK consumers.
- Include typed Java builders, synchronous client resources, sources, and Javadocs.

## [js/v0.2.7](https://github.com/runapi-ai/suno-sdk/releases/tag/js%2Fv0.2.7), [ruby/v0.2.7](https://github.com/runapi-ai/suno-sdk/releases/tag/ruby%2Fv0.2.7), [go/v0.2.7](https://github.com/runapi-ai/suno-sdk/releases/tag/go%2Fv0.2.7), [python/v0.1.0](https://github.com/runapi-ai/suno-sdk/releases/tag/python%2Fv0.1.0) - 2026-06-18

### Changed
- Per-method documentation for all resource methods

## [js/v0.2.6](https://github.com/runapi-ai/suno-sdk/releases/tag/js%2Fv0.2.6), [ruby/v0.2.6](https://github.com/runapi-ai/suno-sdk/releases/tag/ruby%2Fv0.2.6), [go/v0.2.6](https://github.com/runapi-ai/suno-sdk/releases/tag/go%2Fv0.2.6) - 2026-06-01

### Changed
- Align SDK with upstream Input Contract and public API vocabulary changes
- Update endpoint definitions and field constraints

## [js/v0.2.4](https://github.com/runapi-ai/suno-sdk/releases/tag/js%2Fv0.2.4), [ruby/v0.2.4](https://github.com/runapi-ai/suno-sdk/releases/tag/ruby%2Fv0.2.4), [go/v0.2.4](https://github.com/runapi-ai/suno-sdk/releases/tag/go%2Fv0.2.4) - 2026-05-22

### Changed
- Publish JavaScript, Ruby, and Go SDK artifacts for suno with per-language GitHub release tags.
- Refresh public README metadata.

## [v0.2.1](https://github.com/runapi-ai/suno-sdk/releases/tag/v0.2.1) - 2026-05-19

Initial release.
