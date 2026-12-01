package ai.runapi.suno.types;

import com.fasterxml.jackson.annotation.JsonCreator;

/** Model slug for replace section operations. */
public final class ReplaceSectionModel extends SunoValue {
  /** suno-v6 model slug. */
  public static final ReplaceSectionModel SUNO_V6 = new ReplaceSectionModel("suno-v6");
  /** suno-v6-mini model slug. */
  public static final ReplaceSectionModel SUNO_V6_MINI = new ReplaceSectionModel("suno-v6-mini");
  /** suno-v6-wild model slug. */
  public static final ReplaceSectionModel SUNO_V6_WILD = new ReplaceSectionModel("suno-v6-wild");

  /** Creates a model value from a literal model slug. */
  @JsonCreator
  public ReplaceSectionModel(String value) {
    super(value);
  }
}
