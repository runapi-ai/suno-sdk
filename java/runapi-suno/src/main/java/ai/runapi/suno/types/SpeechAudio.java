package ai.runapi.suno.types;

import com.fasterxml.jackson.annotation.JsonAnyGetter;
import com.fasterxml.jackson.annotation.JsonAnySetter;
import com.fasterxml.jackson.annotation.JsonProperty;
import com.fasterxml.jackson.databind.JsonNode;
import java.util.Collections;
import java.util.LinkedHashMap;
import java.util.Map;

/** A generated speech track. */
public final class SpeechAudio {
  @JsonProperty("id")
  private String id;

  @JsonProperty("audio_url")
  private String audioUrl;

  @JsonProperty("duration")
  private Double duration;

  private final Map<String, JsonNode> extraFields = new LinkedHashMap<String, JsonNode>();

  /** Returns the media URL. */
  public String getAudioUrl() {
    return audioUrl;
  }

  public String getId() { return id; }

  public Double getDuration() { return duration; }

  /** Returns unrecognized response fields preserved from the API response. */
  @JsonAnyGetter
  public Map<String, JsonNode> extraFields() {
    return Collections.unmodifiableMap(extraFields);
  }

  @JsonAnySetter
  void putExtraField(String name, JsonNode value) {
    extraFields.put(name, value);
  }
}
