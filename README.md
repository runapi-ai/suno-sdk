<p align="center">
  <a href="https://runapi.ai"><img src="https://runapi.ai/icon.svg" height="56" alt="RunAPI"></a>
</p>

<h3 align="center">
  <a href="https://github.com/runapi-ai/suno-sdk">Suno API SDK for RunAPI</a>
</h3>

<p align="center">
  Suno API SDKs for JavaScript, Python, Ruby, Go, Java, and PHP on RunAPI, covering text-to-music, spoken audio from descriptions or exact scripts, lyric generation and blending, cover audio, music extension, stem separation, voice validation phrase, custom voice, and related audio workflows.
</p>

<div align="center">

[![npm](https://img.shields.io/npm/v/@runapi.ai/suno)](https://www.npmjs.com/package/@runapi.ai/suno)
[![PyPI](https://img.shields.io/pypi/v/runapi-suno)](https://pypi.org/project/runapi-suno/)
[![RubyGems](https://img.shields.io/gem/v/runapi-suno)](https://rubygems.org/gems/runapi-suno)
[![Go Reference](https://pkg.go.dev/badge/github.com/runapi-ai/suno-sdk/go.svg)](https://pkg.go.dev/github.com/runapi-ai/suno-sdk/go)
[![Maven Central](https://img.shields.io/maven-central/v/ai.runapi/runapi-suno)](https://central.sonatype.com/artifact/ai.runapi/runapi-suno)
[![License](https://img.shields.io/github/license/runapi-ai/suno-sdk)](https://github.com/runapi-ai/suno-sdk/blob/main/LICENSE)

</div>
<br/>

The Suno API SDK packages JavaScript, Python, Ruby, Go, Java, and PHP clients for Suno on RunAPI. Use it for text-to-music, spoken audio from descriptions or exact scripts, lyric generation and blending, cover audio, music extension, stem separation, voice validation phrase, custom voice, and related audio workflows when your app needs typed request builders, predictable task polling, file upload helpers, account helpers, and consistent RunAPI errors.

Suno is listed in the RunAPI model catalog at https://runapi.ai/models/suno. Variant pages below carry pricing, rate-limit, and commercial-usage details. The public `suno-sdk` repository groups the non-PHP language packages, examples, CI, and release tags for this model. The PHP package is released from a split Composer repository.

## Install

```bash
npm install @runapi.ai/suno
pip install runapi-suno
gem install runapi-suno
go get github.com/runapi-ai/suno-sdk/go@latest
```

Gradle:

```kotlin
dependencies {
  implementation("ai.runapi:runapi-suno:0.6.0")
}
```

Maven:

```xml
<dependency>
  <groupId>ai.runapi</groupId>
  <artifactId>runapi-suno</artifactId>
  <version>0.6.0</version>
</dependency>
```

Use the Java BOM when installing multiple RunAPI Java modules:

```kotlin
dependencies {
  implementation(platform("ai.runapi:runapi-bom:0.12.2"))
  implementation("ai.runapi:runapi-suno")
}
```

The PHP package is published from the split Composer repository as `runapi-ai/suno`; see https://github.com/runapi-ai/suno-php for PHP install and examples.

## What you can build

- Build apps, agent workflows, batch jobs, and production services around Suno requests.
- Install only the language package your app needs while keeping one model-specific repository for docs and releases.
- Use `create` for submit-only jobs, `get` for status lookup, and `run` for submit-and-poll scripts.
- Combine two caller-authored lyrics texts through the typed `blendLyrics` / `blend_lyrics` resource for each language.
- Create new music from one to four reference audio URLs through the typed `inspireMusic` / `inspire_music` resource.
- Upload local files, URL files, or base64 files through shared RunAPI file helpers.
- Handle validation, authentication, rate limits, insufficient credits, task failures, and polling timeouts through RunAPI SDK errors.

## Java quick start

```java
import ai.runapi.suno.SunoClient;
import ai.runapi.suno.types.TextToMusicParams;
import ai.runapi.suno.types.CompletedTextToMusicResponse;
import ai.runapi.suno.types.TextToMusicModel;

SunoClient client = SunoClient.builder()
    .apiKey(System.getenv("RUNAPI_API_KEY"))
    .build();

CompletedTextToMusicResponse result = client.textToMusic().run(
    TextToMusicParams.builder()
        .model(TextToMusicModel.SUNO_V6)
        .vocalMode("auto_lyrics")
        .prompt("A chill lo-fi beat with soft vocals")
        .durationSeconds(5)
        .build()
);
```

Java packages target Java 8 bytecode and are tested on Java 8, 11, 17, and 21. Each model artifact depends on `ai.runapi:runapi-core`, so application code normally installs only `ai.runapi:runapi-suno`.

## Task lifecycle

Most media endpoints are asynchronous. `create()` submits a task and returns its id, `get(id)` fetches the latest task state, and `run(params)` creates the task and polls until it reaches a terminal state. In web request handlers, prefer `create()` plus webhook or later `get()` polling so the server does not hold a worker open.

## Advanced stem separation

Use `split_stem_advanced` with `stem_name` to extract one target stem and receive both the extracted audio and the mix remaining after its removal:

```typescript
const result = await client.separateAudioStems.run({
  task_id: "source-task-id",
  audio_id: "source-audio-id",
  type: "split_stem_advanced",
  stem_name: "Bass",
});

const pair = result.separated_audios.pairs?.[0];
console.log(pair?.extracted_audio.audio_url, pair?.remaining_audio.audio_url);
```

## Repository layout

- `js/` publishes `@runapi.ai/suno`.
- `python/` publishes `runapi-suno`.
- `ruby/` publishes `runapi-suno`.
- `go/` publishes `github.com/runapi-ai/suno-sdk/go`.
- `java/` publishes `ai.runapi:runapi-suno` and uses `ai.runapi:runapi-core`.

## Public links

- Model page: https://runapi.ai/models/suno
- SDK docs: https://runapi.ai/docs/resources/sdks
- Product docs: https://runapi.ai/docs/api/suno/text-to-music
- SDK repository: https://github.com/runapi-ai/suno-sdk
- PHP package repository: https://github.com/runapi-ai/suno-php
- Skill repository: https://github.com/runapi-ai/suno
- Provider comparison: https://runapi.ai/providers/suno
- Full catalog: https://runapi.ai/models

## Pricing and variants

Use the most specific Suno variant page for pricing, rate limits, and commercial usage:
- [v6](https://runapi.ai/models/suno/v6)
- [v6 mini](https://runapi.ai/models/suno/v6-mini)
- [v6 wild](https://runapi.ai/models/suno/v6-wild)
- [Speech](https://runapi.ai/models/suno/speech)


Default pricing link for the Suno SDK: https://runapi.ai/models/suno/v6

## File storage

RunAPI-generated file URLs are temporary. Download and store generated images, videos, audio, or other files in your own durable storage within 7 days; do not treat returned URLs as long-term assets.

## FAQ

### Which package should I install for Suno work?

Install the model package for your language: `@runapi.ai/suno` on npm, `runapi-suno` on PyPI, `runapi-suno` on RubyGems, `github.com/runapi-ai/suno-sdk/go`, `ai.runapi:runapi-suno` on Maven Central, or `runapi-ai/suno` on Packagist. Install core SDK packages only when you are building shared SDK infrastructure.

### Where should public links point?

Primary Suno links point to https://runapi.ai/models/suno. Pricing and usage-policy links point to variant pages such as https://runapi.ai/models/suno/v6. Provider comparisons point to https://runapi.ai/providers/suno, and broad browsing points to https://runapi.ai/models.

## License

Licensed under the Apache License, Version 2.0.
