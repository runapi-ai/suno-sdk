import type { HttpClient, RequestOptions, PollingOptions } from '@runapi.ai/core';
import { compactParams } from '@runapi.ai/core';
import { pollUntilComplete } from '@runapi.ai/core/internal';
import type { CompletedTextToSpeechResponse, TextToSpeechParams, TextToSpeechResponse, TaskCreateResponse } from '../types';

const ENDPOINT = '/api/v1/suno/text_to_speech';

/** Generates spoken audio from a description or an exact script. */
export class TextToSpeech {
  constructor(private readonly http: HttpClient) {}

  /**
   * Create a text to speech task and wait until complete.
   * @param params Text to speech parameters.
   * @param options Per-request and polling overrides.
   * @returns The completed text to speech response.
   */
  async run(params: TextToSpeechParams, options?: RequestOptions & PollingOptions): Promise<CompletedTextToSpeechResponse> {
    const { id } = await this.create(params, options);
    const response = await pollUntilComplete<TextToSpeechResponse>(() => this.get(id, options), {
      maxWaitMs: options?.maxWaitMs,
      pollIntervalMs: options?.pollIntervalMs,
    });
    return response as CompletedTextToSpeechResponse;
  }

  /**
   * Create a text to speech task; returns immediately with a task id.
   * @param params Text to speech parameters.
   * @param options Per-request overrides.
   * @returns The task creation result.
   */
  async create(params: TextToSpeechParams, options?: RequestOptions): Promise<TaskCreateResponse> {
    return this.http.request<TaskCreateResponse>('POST', ENDPOINT, {
      body: compactParams(params),
      ...options,
    });
  }

  /**
   * Fetch the current status of a text to speech task.
   * @param id The task id.
   * @param options Per-request overrides.
   * @returns The current text to speech task status.
   */
  async get(id: string, options?: RequestOptions): Promise<TextToSpeechResponse> {
    return this.http.request<TextToSpeechResponse>('GET', `${ENDPOINT}/${id}`, {
      ...options,
    });
  }
}
