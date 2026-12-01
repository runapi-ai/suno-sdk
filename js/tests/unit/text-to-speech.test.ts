import { describe, it, expect, vi } from 'vitest';
import { SunoClient } from '../../src/client';
import { TextToSpeech } from '../../src/resources/text-to-speech';
import type { HttpClient } from '@runapi.ai/core';

describe('TextToSpeech', () => {
  it('creates a simple task and preserves custom_mode=false', async () => {
    const http: HttpClient = { request: vi.fn().mockResolvedValue({ id: 'speech-1', status: 'processing' }) };
    const resource = new TextToSpeech(http);
    expect(await resource.create({ model: 'suno-speech', custom_mode: false, prompt: 'A welcome message' }))
      .toEqual({ id: 'speech-1', status: 'processing' });
    expect(http.request).toHaveBeenCalledWith('POST', '/api/v1/suno/text_to_speech', {
      body: { model: 'suno-speech', custom_mode: false, prompt: 'A welcome message' },
    });
    expect(new SunoClient({ apiKey: 'test-key' }).textToSpeech).toBeInstanceOf(TextToSpeech);
  });

  it('submits advanced parameters and decodes completed audio', async () => {
    const completed = { id: 'speech-1', status: 'completed', audios: [{ id: 'audio-1', audio_url: 'https://file.runapi.ai/speech.mp3', duration: 2.5 }] };
    const http: HttpClient = { request: vi.fn().mockResolvedValueOnce({ id: 'speech-1', status: 'processing' }).mockResolvedValueOnce(completed) };
    const resource = new TextToSpeech(http);
    await resource.create({ model: 'suno-speech', custom_mode: true, script: 'Hello.', tone: 'Calm', variety: 0, vocal_gender: 'female', background_music: false });
    expect(http.request).toHaveBeenNthCalledWith(1, 'POST', '/api/v1/suno/text_to_speech', {
      body: { model: 'suno-speech', custom_mode: true, script: 'Hello.', tone: 'Calm', variety: 0, vocal_gender: 'female', background_music: false },
    });
    const response = await resource.get('speech-1');
    expect(http.request).toHaveBeenLastCalledWith('GET', '/api/v1/suno/text_to_speech/speech-1', {});
    expect(response).toEqual(completed);
    expect(response.audios?.[0].duration).toBe(2.5);
  });
});
