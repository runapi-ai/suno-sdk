import pytest

from runapi.core import ApiResponse, config
from runapi.core.errors import AuthenticationError
from runapi.suno import SunoClient
from runapi.suno import resources as R
from runapi.suno.types import (
    AudioExportResponse,
    BoostStyleResponse,
    CheckVoiceResponse,
    CompletedAudioExportResponse,
    CompletedMusicFromSampleResponse,
    CompletedMusicVisualizationResponse,
    CompletedTextToMusicResponse,
    GeneratePersonaResponse,
    GetTimestampedLyricsResponse,
    MusicFromSampleResponse,
    MusicVisualizationResponse,
    PersonaCreationResponse,
    PersonaResourceResponse,
    SeparateAudioStemsResponse,
    TextToMusicResponse,
    VoiceCreationResponse,
    VoiceResourceResponse,
)


class FakeHttp:
    def __init__(self, *responses):
        self._responses = list(responses)
        self.calls = []
        self.options = []

    def request(self, method, path, body=None, options=None):
        self.calls.append((method, path, body))
        self.options.append(options)
        if self._responses:
            return self._responses.pop(0)
        return {"id": "task_1", "status": "pending"}


@pytest.fixture(autouse=True)
def reset_config(monkeypatch):
    monkeypatch.delenv("RUNAPI_API_KEY", raising=False)
    monkeypatch.setattr(config, "api_key", None)
    yield


# --- auth -----------------------------------------------------------------


def test_accepts_api_key_parameter():
    assert isinstance(SunoClient(api_key="k", http_client=FakeHttp()), SunoClient)


def test_falls_back_to_global(monkeypatch):
    monkeypatch.setattr(config, "api_key", "global-key")
    assert isinstance(SunoClient(http_client=FakeHttp()), SunoClient)


def test_falls_back_to_env(monkeypatch):
    monkeypatch.setenv("RUNAPI_API_KEY", "env-key")
    assert isinstance(SunoClient(http_client=FakeHttp()), SunoClient)


def test_raises_without_api_key():
    with pytest.raises(AuthenticationError, match="API key is required"):
        SunoClient()


# --- injection / accessors ------------------------------------------------


def test_uses_injected_http_client():
    fake = FakeHttp()
    client = SunoClient(api_key="k", http_client=fake)
    assert client.text_to_music._http is fake
    assert client.boost_style._http is fake


def test_exposes_all_resource_accessors():
    client = SunoClient(api_key="k", http_client=FakeHttp())
    expected = {
        "text_to_music": R.TextToMusic,
        "extend_music": R.ExtendMusic,
        "generate_artwork": R.GenerateArtwork,
        "cover_audio": R.CoverAudio,
        "add_instrumental": R.AddInstrumental,
        "add_vocals": R.AddVocals,
        "stitch_audio": R.StitchAudio,
        "remaster_audio": R.RemasterAudio,
        "add_samples": R.AddSamples,
        "inspire_music": R.InspireMusic,
        "separate_audio_stems": R.SeparateAudioStems,
        "generate_midi": R.GenerateMidi,
        "convert_audio": R.ConvertAudio,
        "visualize_music": R.VisualizeMusic,
        "generate_lyrics": R.GenerateLyrics,
        "blend_lyrics": R.BlendLyrics,
        "get_timestamped_lyrics": R.GetTimestampedLyrics,
        "replace_section": R.ReplaceSection,
        "create_mashup": R.CreateMashup,
        "text_to_sound": R.TextToSound,
        "voice_to_validation_phrase": R.VoiceToValidationPhrase,
        "regenerate_validation_phrase": R.RegenerateValidationPhrase,
        "generate_voice": R.GenerateVoice,
        "check_voice": R.CheckVoice,
        "generate_persona": R.GeneratePersona,
        "boost_style": R.BoostStyle,
        "personas": R.Personas,
        "voices": R.Voices,
        "style_expansions": R.StyleExpansions,
        "timestamped_lyrics": R.TimestampedLyrics,
        "audio_exports": R.AudioExports,
        "music_visualizations": R.MusicVisualizations,
        "music_from_sample": R.MusicFromSample}
    assert len(expected) == 33
    for name, cls in expected.items():
        assert isinstance(getattr(client, name), cls), name


# --- async request shapes -------------------------------------------------


def test_create_posts_compacted_body():
    fake = FakeHttp({"id": "t1", "status": "pending"})
    client = SunoClient(api_key="k", http_client=fake)
    result = client.text_to_music.create(
        model="suno-v6", vocal_mode="auto_lyrics", prompt="hello", title=None
    )
    assert fake.calls == [
        (
            "post",
            "/api/v1/suno/text_to_music",
            {"model": "suno-v6", "vocal_mode": "auto_lyrics", "prompt": "hello"},
        )]
    assert isinstance(result, TextToMusicResponse)


def test_create_accepts_canonical_voice_handle():
    fake = FakeHttp({"id": "voice_task", "status": "pending"})
    client = SunoClient(api_key="k", http_client=fake)
    client.text_to_music.create(
        model="suno-v6", vocal_mode="exact_lyrics", lyrics="[Verse] hello",
        style="acoustic pop", title="Hello", voice_id="res_voice_handle",
    )
    assert fake.calls[0][2]["voice_id"] == "res_voice_handle"


def test_get_fetches_by_id():
    fake = FakeHttp({"id": "t1", "status": "processing"})
    client = SunoClient(api_key="k", http_client=fake)
    client.text_to_music.get("t1")
    assert fake.calls == [("get", "/api/v1/suno/text_to_music/t1", None)]


def test_blend_lyrics_posts_flat_lyrics_pair():
    fake = FakeHttp({"id": "blend_1", "status": "processing"})
    client = SunoClient(api_key="k", http_client=fake)

    client.blend_lyrics.create(lyrics_a="First verse", lyrics_b="Second verse")

    assert fake.calls == [
        ("post", "/api/v1/suno/blend_lyrics", {"lyrics_a": "First verse", "lyrics_b": "Second verse"})]


def test_audio_actions_post_public_request_shapes():
    fake = FakeHttp()
    client = SunoClient(api_key="k", http_client=fake)

    client.stitch_audio.create(model="suno-v6", source_task_id="source", audio_id="audio")
    client.remaster_audio.create(model="suno-v6", source_task_id="source", audio_id="audio")
    client.add_samples.create(
        model="suno-v6", audio_url="https://file.runapi.ai/source.mp3", prompt="Add a crisp handclap sample to the chorus", start_seconds=5, end_seconds=20
    )
    client.inspire_music.create(
        model="suno-v6",
        audio_urls=["https://file.runapi.ai/inspiration-one.mp3", "https://file.runapi.ai/inspiration-two.mp3"],
    )

    assert fake.calls == [
        ("post", "/api/v1/suno/stitch_audio", {"model": "suno-v6", "source_task_id": "source", "audio_id": "audio"}),
        ("post", "/api/v1/suno/remaster_audio", {"model": "suno-v6", "source_task_id": "source", "audio_id": "audio"}),
        ("post", "/api/v1/suno/add_samples", {
            "model": "suno-v6", "audio_url": "https://file.runapi.ai/source.mp3", "prompt": "Add a crisp handclap sample to the chorus", "start_seconds": 5, "end_seconds": 20}),
        ("post", "/api/v1/suno/inspire_music", {
            "model": "suno-v6",
            "audio_urls": ["https://file.runapi.ai/inspiration-one.mp3", "https://file.runapi.ai/inspiration-two.mp3"]})]


def test_run_narrows_completed_type():
    fake = FakeHttp(
        {"id": "t1", "status": "pending"},
        {
            "id": "t1",
            "status": "completed", "usage": {"cost": 0.05},
            "audios": [{"id": "a1", "audio_url": "https://x/y.mp3"}]},
    )
    client = SunoClient(api_key="k", http_client=fake)
    result = client.text_to_music.run(
        model="suno-v6", vocal_mode="auto_lyrics", prompt="a calm tune"
    )
    assert isinstance(result, CompletedTextToMusicResponse)
    assert result.audios[0].audio_url == "https://x/y.mp3"


def test_extend_music_run_narrows_completed():
    fake = FakeHttp(
        {"id": "t2", "status": "pending"},
        {"id": "t2", "status": "completed", "usage": {"cost": 0.05}, "audios": [{"id": "a2"}]},
    )
    client = SunoClient(api_key="k", http_client=fake)
    result = client.extend_music.run(
        task_id="src", parameter_mode="source", model="suno-v6"
    )
    from runapi.suno.types import CompletedExtendMusicResponse

    assert isinstance(result, CompletedExtendMusicResponse)


# --- synchronous request shapes -------------------------------------------


def test_check_voice_sync_run():
    fake = FakeHttp({"is_available": True})
    client = SunoClient(api_key="k", http_client=fake)
    result = client.check_voice.run(task_id="t9")
    assert fake.calls == [("post", "/api/v1/suno/check_voice", {"task_id": "t9"})]
    assert isinstance(result, CheckVoiceResponse)
    assert result.is_available is True


def test_boost_style_sync_run():
    fake = FakeHttp({"style": "dreamy synthwave"})
    client = SunoClient(api_key="k", http_client=fake)
    result = client.boost_style.run(description="make it dreamy")
    assert fake.calls == [("post", "/api/v1/suno/boost_style", {"description": "make it dreamy"})]
    assert isinstance(result, BoostStyleResponse)


def test_generate_persona_sync_run():
    fake = FakeHttp({"persona": {"id": "p1", "name": "Echo", "description": "soft"}})
    client = SunoClient(api_key="k", http_client=fake)
    result = client.generate_persona.run(
        task_id="t", audio_id="a", name="Echo", description="soft"
    )
    assert isinstance(result, GeneratePersonaResponse)
    assert result.persona.name == "Echo"


def test_get_timestamped_lyrics_sync_run():
    fake = FakeHttp({"aligned_words": [{"word": "hi", "success": True, "start_time": 0.0, "end_time": 0.5, "palign": 1.0}]})
    client = SunoClient(api_key="k", http_client=fake)
    result = client.get_timestamped_lyrics.run(task_id="t", audio_id="a")
    assert fake.calls == [
        ("post", "/api/v1/suno/get_timestamped_lyrics", {"task_id": "t", "audio_id": "a"})]
    assert isinstance(result, GetTimestampedLyricsResponse)


def test_replace_section_accepts_duration_longer_than_sixty_seconds():
    fake = FakeHttp({"id": "section_1", "status": "processing"})
    client = SunoClient(api_key="k", http_client=fake)
    client.replace_section.create(
        task_id="t",
        audio_id="a",
        lyrics="x",
        full_lyrics="[Verse] x",
        tags="y",
        title="z",
        infill_start_time=10.0,
        infill_end_time=71.0,
    )

    assert fake.calls[0][1] == "/api/v1/suno/replace_section"


def test_replace_section_accepts_decimal_duration_of_exactly_ten_seconds():
    fake = FakeHttp({"id": "section_1", "status": "processing"})
    client = SunoClient(api_key="k", http_client=fake)
    client.replace_section.create(
        task_id="t",
        audio_id="a",
        lyrics="x",
        full_lyrics="[Verse] x",
        tags="y",
        title="z",
        infill_start_time=6.016,
        infill_end_time=16.016,
    )

    assert fake.calls[0][1] == "/api/v1/suno/replace_section"


def test_replace_section_upload_source_posts_body():
    fake = FakeHttp({"id": "section_1", "status": "pending"})
    client = SunoClient(api_key="k", http_client=fake)
    client.replace_section.create(
        upload_url="https://cdn.runapi.ai/public/samples/music.mp3",
        model="suno-v6",
        lyrics="x",
        full_lyrics="[Verse] x",
        tags="y",
        title="z",
        infill_start_time=10.0,
        infill_end_time=20.0,
    )
    assert fake.calls == [
        (
            "post",
            "/api/v1/suno/replace_section",
            {
                "upload_url": "https://cdn.runapi.ai/public/samples/music.mp3",
                "model": "suno-v6",
                "lyrics": "x",
                "full_lyrics": "[Verse] x",
                "tags": "y",
                "title": "z",
                "infill_start_time": 10.0,
                "infill_end_time": 20.0},
        )
    ]


def test_separate_audio_stems_advanced_payload():
    fake = FakeHttp({"id": "advanced_1", "status": "processing"})
    client = SunoClient(api_key="k", http_client=fake)

    client.separate_audio_stems.create(
        task_id="t", audio_id="a", type="split_stem_advanced", stem_name="Bass"
    )

    assert fake.calls == [
        (
            "post",
            "/api/v1/suno/separate_audio_stems",
            {"task_id": "t", "audio_id": "a", "type": "split_stem_advanced", "stem_name": "Bass"},
        )
    ]


def test_separate_audio_stems_advanced_response_is_typed():
    fake = FakeHttp(
        {
            "id": "advanced_1",
            "status": "completed", "usage": {"cost": 0.05},
            "separated_audios": {
                "pairs": [
                    {
                        "stem_name": "Bass",
                        "extracted_audio": {
                            "id": "audio-bass",
                            "duration_seconds": 116.28,
                            "audio_url": "https://file.runapi.ai/bass.mp3"},
                        "remaining_audio": {
                            "id": "audio-without-bass",
                            "duration_seconds": 116.28,
                            "audio_url": "https://file.runapi.ai/without-bass.mp3"}}
                ]
            }}
    )
    client = SunoClient(api_key="k", http_client=fake)

    response = client.separate_audio_stems.get("advanced_1")
    pair = response.separated_audios.pairs[0]

    assert isinstance(response, SeparateAudioStemsResponse)
    assert pair.stem_name == "Bass"
    assert pair.extracted_audio.id == "audio-bass"
    assert pair.remaining_audio.audio_url == "https://file.runapi.ai/without-bass.mp3"


def test_response_without_status_coerces_cleanly():
    # Regression: status is optional (matching the base TaskResponse and every
    # other line) — a response body omitting status must coerce, not raise
    # "status is required" before polling can decide.
    from runapi.core import BaseModel
    from runapi.suno.types import TextToMusicResponse

    m = BaseModel.coerce({"id": "t1", "audios": []}, as_=TextToMusicResponse)
    assert m.id == "t1"
    assert m.status is None


# --- provider-neutral resources -------------------------------------------

PERSONA_ID = "res_" + "a" * 48


def test_personas_run_posts_compacted_body_and_decodes_persona():
    fake = FakeHttp({"persona": {"id": PERSONA_ID, "name": "Echo", "description": "soft and airy"}})
    client = SunoClient(api_key="k", http_client=fake)

    result = client.personas.run(
        source_task_id="task_1",
        source_audio_id="audio_1",
        name="Echo",
        description="soft and airy",
    )

    assert fake.calls == [
        (
            "post",
            "/api/v1/personas",
            {
                "source_task_id": "task_1",
                "source_audio_id": "audio_1",
                "name": "Echo",
                "description": "soft and airy"},
        )]
    assert isinstance(result, PersonaCreationResponse)
    assert result.persona.name == "Echo"


def test_personas_run_follows_accepted_task_to_stored_result():
    location = "https://runapi.ai/api/v1/tasks/task_1"
    fake = FakeHttp(
        ApiResponse({"id": "task_1", "status": "pending"}, {"Location": location}, status_code=202),
        ApiResponse(
            {
                "id": "task_1",
                "status": "completed", "usage": {"cost": 0.05},
                "response": {
                    "status": 200,
                    "content_type": "application/json",
                    "headers": {},
                    "body": {"persona": {"id": PERSONA_ID, "name": "Echo"}}}}
        ),
    )
    client = SunoClient(api_key="k", http_client=fake)

    result = client.personas.run(
        source_task_id="task_1", source_audio_id="audio_1", name="Echo", description="soft and airy"
    )

    assert [call[:2] for call in fake.calls] == [("post", "/api/v1/personas"), ("get", location)]
    assert fake.options[0].headers["Idempotency-Key"]
    assert fake.options[1].headers == fake.options[0].headers
    assert isinstance(result, PersonaCreationResponse)
    assert result.persona.id == PERSONA_ID


def test_personas_get_decodes_resource_envelope():
    fake = FakeHttp(
        {
            "persona": {"id": PERSONA_ID, "name": "Echo", "description": "soft and airy"},
            "status": "available"}
    )
    client = SunoClient(api_key="k", http_client=fake)

    result = client.personas.get(PERSONA_ID)

    assert fake.calls == [("get", f"/api/v1/personas/{PERSONA_ID}", None)]
    assert isinstance(result, PersonaResourceResponse)
    assert result.status == "available"


def test_voices_run_posts_recording_and_decodes_voice():
    fake = FakeHttp({"voice": {"id": "res_1", "name": "Narrator"}})
    client = SunoClient(api_key="k", http_client=fake)

    result = client.voices.run(source_audio_url="https://cdn.runapi.ai/narrator.mp3", name=None)

    assert fake.calls == [
        ("post", "/api/v1/voices", {"source_audio_url": "https://cdn.runapi.ai/narrator.mp3"})]
    assert isinstance(result, VoiceCreationResponse)
    assert result.voice.id == "res_1"


def test_voices_get_decodes_resource_envelope():
    fake = FakeHttp(
        {
            "voice": {"id": "res_1", "name": "Narrator"},
            "status": "failed"}
    )
    client = SunoClient(api_key="k", http_client=fake)

    result = client.voices.get("res_1")

    assert fake.calls == [("get", "/api/v1/voices/res_1", None)]
    assert isinstance(result, VoiceResourceResponse)
    assert result.status == "failed"


def test_style_expansions_run_posts_description():
    fake = FakeHttp({"style": "dreamy synthwave"})
    client = SunoClient(api_key="k", http_client=fake)

    result = client.style_expansions.run(description="dreamy synth")

    assert fake.calls == [("post", "/api/v1/style_expansions", {"description": "dreamy synth"})]
    assert isinstance(result, BoostStyleResponse)
    assert result.style == "dreamy synthwave"


def test_timestamped_lyrics_run_posts_audio_reference():
    fake = FakeHttp(
        {
            "aligned_words": [
                {"word": "hi", "success": True, "start_time": 0.0, "end_time": 0.5, "palign": 1.0}],
            "waveform_data": [0.1, 0.2],
            "hoct_cer": 0.02,
            "is_streamed": False}
    )
    client = SunoClient(api_key="k", http_client=fake)

    result = client.timestamped_lyrics.run(source_audio_id=PERSONA_ID, source_task_id=None)

    assert fake.calls == [("post", "/api/v1/timestamped_lyrics", {"source_audio_id": PERSONA_ID})]
    assert isinstance(result, GetTimestampedLyricsResponse)
    assert result.aligned_words[0].word == "hi"
    assert result.waveform_data == [0.1, 0.2]


def test_audio_exports_create_posts_compacted_body():
    fake = FakeHttp({"id": "export_1", "status": "pending"})
    client = SunoClient(api_key="k", http_client=fake)

    result = client.audio_exports.create(
        source_audio_id="res_1", source_task_id="task_1", callback_url=None
    )

    assert fake.calls == [
        ("post", "/api/v1/audio_exports", {"source_audio_id": "res_1", "source_task_id": "task_1"})]
    assert isinstance(result, AudioExportResponse)
    assert result.id == "export_1"


def test_audio_exports_run_narrows_completed_response():
    fake = FakeHttp(
        {"id": "export_1", "status": "pending"},
        {
            "id": "export_1",
            "status": "completed", "usage": {"cost": 0.05},
            "wav_url": "https://file.runapi.ai/track.wav"},
    )
    client = SunoClient(api_key="k", http_client=fake)

    result = client.audio_exports.run(source_audio_id="res_1")

    assert fake.calls == [
        ("post", "/api/v1/audio_exports", {"source_audio_id": "res_1"}),
        ("get", "/api/v1/audio_exports/export_1", None)]
    assert isinstance(result, CompletedAudioExportResponse)
    assert result.wav_url == "https://file.runapi.ai/track.wav"


def test_music_visualizations_create_posts_compacted_body():
    fake = FakeHttp({"id": "viz_1", "status": "pending"})
    client = SunoClient(api_key="k", http_client=fake)

    result = client.music_visualizations.create(
        source_audio_id="res_1",
        author="Ada",
        callback_url="https://hooks.example.test/visualizations",
    )

    assert fake.calls == [
        (
            "post",
            "/api/v1/music_visualizations",
            {
                "source_audio_id": "res_1",
                "author": "Ada",
                "callback_url": "https://hooks.example.test/visualizations"},
        )]
    assert isinstance(result, MusicVisualizationResponse)
    assert result.id == "viz_1"


def test_music_visualizations_run_narrows_completed_response():
    fake = FakeHttp(
        {"id": "viz_1", "status": "pending"},
        {
            "id": "viz_1",
            "status": "completed", "usage": {"cost": 0.05},
            "video_url": "https://file.runapi.ai/visualization.mp4"},
    )
    client = SunoClient(api_key="k", http_client=fake)

    result = client.music_visualizations.run(source_audio_id="res_1", domain_name="runapi.ai")

    assert fake.calls == [
        ("post", "/api/v1/music_visualizations", {"source_audio_id": "res_1", "domain_name": "runapi.ai"}),
        ("get", "/api/v1/music_visualizations/viz_1", None)]
    assert isinstance(result, CompletedMusicVisualizationResponse)
    assert result.video_url == "https://file.runapi.ai/visualization.mp4"


def test_music_from_sample_create_posts_compacted_body():
    fake = FakeHttp({"id": "sample_1", "status": "pending"})
    client = SunoClient(api_key="k", http_client=fake)

    result = client.music_from_sample.create(
        model="suno-v6",
        audio_url="https://cdn.runapi.ai/sample.mp3",
        start_seconds=12,
        end_seconds=32,
        prompt=None,
    )

    assert fake.calls == [
        (
            "post",
            "/api/v1/music_from_sample",
            {
                "model": "suno-v6",
                "audio_url": "https://cdn.runapi.ai/sample.mp3",
                "start_seconds": 12,
                "end_seconds": 32},
        )]
    assert isinstance(result, MusicFromSampleResponse)
    assert result.id == "sample_1"


def test_music_from_sample_run_narrows_completed_response():
    fake = FakeHttp(
        {"id": "sample_1", "status": "pending"},
        {
            "id": "sample_1",
            "status": "completed", "usage": {"cost": 0.05},
            "audios": [{"id": "a1", "audio_url": "https://file.runapi.ai/sample.mp3"}]},
    )
    client = SunoClient(api_key="k", http_client=fake)

    result = client.music_from_sample.run(
        model="suno-v6", audio_url="https://cdn.runapi.ai/sample.mp3", start_seconds=12, end_seconds=32
    )

    assert fake.calls == [
        (
            "post",
            "/api/v1/music_from_sample",
            {
                "model": "suno-v6",
                "audio_url": "https://cdn.runapi.ai/sample.mp3",
                "start_seconds": 12,
                "end_seconds": 32},
        ),
        ("get", "/api/v1/music_from_sample/sample_1", None)]
    assert isinstance(result, CompletedMusicFromSampleResponse)
    assert result.audios[0].audio_url == "https://file.runapi.ai/sample.mp3"


def test_raw_log_retention_responses():
    import json
    from pathlib import Path
    fixtures = Path(__file__).resolve().parents[4] / "testdata"
    music_path = fixtures / "raw-log-retention-music.json"
    lyrics_path = fixtures / "raw-log-retention-lyrics.json"
    if not music_path.is_file() or not lyrics_path.is_file():
        pytest.skip("Monorepo testdata fixtures are not bundled in standalone package.")
    music = json.loads(music_path.read_text())
    lyrics = json.loads(lyrics_path.read_text())
    client = SunoClient(api_key="k", http_client=FakeHttp(music, lyrics))
    result = client.text_to_music.get("retained-music")
    assert result.audios[0].id == ""
    assert result.audios[0].audio_url == "https://file.runapi.ai/retained-track"
    assert result.audios[0].lyrics is None
    deleted = client.generate_lyrics.get("deleted-lyrics")
    assert deleted.id == "deleted-lyrics"
    assert deleted.to_dict()["payload_retained"] is False


def test_text_to_speech_create_and_get():
    http = FakeHttp(
        {"id": "speech-1", "status": "processing"},
        {"id": "speech-1", "status": "completed", "audios": [{"id": "audio-1", "audio_url": "https://file.runapi.ai/speech.mp3", "duration": 2.5}]},
    )
    client = SunoClient(api_key="k", http_client=http)
    created = client.text_to_speech.create(model="suno-speech", custom_mode=False, prompt="A welcome message")
    result = client.text_to_speech.get(created.id)
    assert http.calls == [
        ("post", "/api/v1/suno/text_to_speech", {"model": "suno-speech", "custom_mode": False, "prompt": "A welcome message"}),
        ("get", "/api/v1/suno/text_to_speech/speech-1", None),
    ]
    assert result.audios[0].id == "audio-1"
    assert result.audios[0].audio_url == "https://file.runapi.ai/speech.mp3"
    assert result.audios[0].duration == 2.5


def test_text_to_speech_advanced_run():
    http = FakeHttp(
        {"id": "speech-1", "status": "processing"},
        {"id": "speech-1", "status": "completed", "audios": [{"id": "audio-1", "audio_url": "https://file.runapi.ai/speech.mp3", "duration": 2.5}]},
    )
    client = SunoClient(api_key="k", http_client=http)
    result = client.text_to_speech.run(model="suno-speech", custom_mode=True, script="Hello.", variety=0, background_music=False)
    assert http.calls[0] == ("post", "/api/v1/suno/text_to_speech", {"model": "suno-speech", "custom_mode": True, "script": "Hello.", "variety": 0, "background_music": False})
    assert result.audios[0].duration == 2.5
