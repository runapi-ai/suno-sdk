import { existsSync, readFileSync } from 'node:fs';
import { describe, it, expect, vi, beforeEach } from 'vitest';
import { TextToMusic } from '../../src/resources/text-to-music';
import type { HttpClient } from '@runapi.ai/core';
import type { TextToMusicResponse, TaskCreateResponse } from '../../src/types';

describe('TextToMusic', () => {
  const mockHttp: HttpClient = {
    request: vi.fn(),
  };

  beforeEach(() => {
    vi.clearAllMocks();
  });

  describe('create', () => {
    it('should send a canonical Voice handle', async () => {
      vi.mocked(mockHttp.request).mockResolvedValueOnce({ id: 'task-voice' });

      const textToMusic = new TextToMusic(mockHttp);
      await textToMusic.create({
        vocal_mode: 'exact_lyrics',
        lyrics: '[Verse] hello',
        style: 'acoustic pop',
        title: 'Hello',
        model: 'suno-v6',
        voice_id: 'res_voice_handle',
      });

      expect(mockHttp.request).toHaveBeenCalledWith('POST', '/api/v1/suno/text_to_music', {
        body: expect.objectContaining({ voice_id: 'res_voice_handle' }),
      });
    });

    it('should send correct request for simple mode', async () => {
      const mockResponse: TaskCreateResponse = { id: 'task-123' };
      vi.mocked(mockHttp.request).mockResolvedValueOnce(mockResponse);

      const textToMusic = new TextToMusic(mockHttp);
      const result = await textToMusic.create({
        vocal_mode: 'auto_lyrics',
        prompt: 'A chill lo-fi beat',
        model: 'suno-v6',
      });

      expect(mockHttp.request).toHaveBeenCalledWith(
        'POST',
        '/api/v1/suno/text_to_music',
        {
          body: {
            vocal_mode: 'auto_lyrics',
            prompt: 'A chill lo-fi beat',
            model: 'suno-v6',
          },
        }
      );
      expect(result).toEqual(mockResponse);
    });

    it('should accept a Style Persona in auto-lyrics mode', async () => {
      const mockResponse: TaskCreateResponse = { id: 'task-persona' };
      vi.mocked(mockHttp.request).mockResolvedValueOnce(mockResponse);

      const textToMusic = new TextToMusic(mockHttp);
      await textToMusic.create({
        vocal_mode: 'auto_lyrics',
        prompt: 'A warm acoustic pop song',
        model: 'suno-v6',
        persona_id: 'persona-style',
        persona_type: 'style',
      });

      expect(mockHttp.request).toHaveBeenCalledWith(
        'POST',
        '/api/v1/suno/text_to_music',
        {
          body: {
            vocal_mode: 'auto_lyrics',
            prompt: 'A warm acoustic pop song',
            model: 'suno-v6',
            persona_id: 'persona-style',
            persona_type: 'style',
          },
        }
      );
    });

    it('should send correct request with exact lyrics', async () => {
      const mockResponse: TaskCreateResponse = { id: 'task-456' };
      vi.mocked(mockHttp.request).mockResolvedValueOnce(mockResponse);

      const textToMusic = new TextToMusic(mockHttp);
      const result = await textToMusic.create({
        vocal_mode: 'exact_lyrics',
        lyrics: '[Verse] Soft piano melodies',
        style: 'Classical',
        title: 'Peaceful Piano',
        model: 'suno-v6',
      });

      expect(mockHttp.request).toHaveBeenCalledWith(
        'POST',
        '/api/v1/suno/text_to_music',
        {
          body: {
            vocal_mode: 'exact_lyrics',
            lyrics: '[Verse] Soft piano melodies',
            style: 'Classical',
            title: 'Peaceful Piano',
            model: 'suno-v6',
          },
        }
      );
      expect(result).toEqual(mockResponse);
    });

    it('should include optional parameters', async () => {
      const mockResponse: TaskCreateResponse = { id: 'task-789' };
      vi.mocked(mockHttp.request).mockResolvedValueOnce(mockResponse);

      const textToMusic = new TextToMusic(mockHttp);
      await textToMusic.create({
        vocal_mode: 'exact_lyrics',
        lyrics: '[Verse] Upbeat rhythm',
        style: 'Pop',
        title: 'Upbeat Rhythm',
        model: 'suno-v6',
        callback_url: 'https://your-domain.com/webhook',
        vocal_gender: 'male',
        persona_id: 'persona_123',
        persona_type: 'style',
        style_weight: 0.65,
        weirdness_constraint: 0.72,
      });

      expect(mockHttp.request).toHaveBeenCalledWith(
        'POST',
        '/api/v1/suno/text_to_music',
        {
          body: {
            vocal_mode: 'exact_lyrics',
            lyrics: '[Verse] Upbeat rhythm',
            style: 'Pop',
            title: 'Upbeat Rhythm',
            model: 'suno-v6',
            callback_url: 'https://your-domain.com/webhook',
            vocal_gender: 'male',
            persona_id: 'persona_123',
            persona_type: 'style',
            style_weight: 0.65,
            weirdness_constraint: 0.72,
          },
        }
      );
    });

  });

  describe('get', () => {
    it('should fetch task status by ID', async () => {
      const mockResponse: TextToMusicResponse = {
        id: 'task-123',
        status: 'processing',
        generation_stage: 'text_generated',
      };
      vi.mocked(mockHttp.request).mockResolvedValueOnce(mockResponse);

      const textToMusic = new TextToMusic(mockHttp);
      const result = await textToMusic.get('task-123');

      expect(mockHttp.request).toHaveBeenCalledWith(
        'GET',
        '/api/v1/suno/text_to_music/task-123',
        {}
      );
      expect(result).toEqual(mockResponse);
    });

    it('should return completed status with audios', async () => {
      const mockResponse: TextToMusicResponse = {
        id: 'task-123',
        status: 'completed',
        generation_stage: 'all_audios_ready',
        audios: [
          {
            id: 'audio-1',
            audio_url: 'https://cdn.runapi.ai/public/samples/audio.mp3',
            stream_audio_url: 'https://cdn.runapi.ai/public/samples/music.mp3',
            image_url: 'https://cdn.runapi.ai/public/samples/cover.jpg',
            lyrics: '[Verse] Generated lyrics...',
            model_name: 'chirp-v4-5-plus',
            title: 'Song Title',
            tags: ['chill', 'lo-fi'],
            duration: 198.44,
          },
        ],
      };
      vi.mocked(mockHttp.request).mockResolvedValueOnce(mockResponse);

      const textToMusic = new TextToMusic(mockHttp);
      const result = await textToMusic.get('task-123');

      expect(result.status).toBe('completed');
      expect(result.audios).toHaveLength(1);
      expect(result.audios?.[0].audio_url).toBe('https://cdn.runapi.ai/public/samples/audio.mp3');
    });

    it('should return failed status with error', async () => {
      const mockResponse: TextToMusicResponse = {
        id: 'task-123',
        status: 'failed',
        generation_stage: 'failed',
        error: 'Content policy violation',
      };
      vi.mocked(mockHttp.request).mockResolvedValueOnce(mockResponse);

      const textToMusic = new TextToMusic(mockHttp);
      const result = await textToMusic.get('task-123');

      expect(result.status).toBe('failed');
      expect(result.error).toBe('Content policy violation');
    });
  });

  describe('run', () => {
    it('should create and poll until completion', async () => {
      const createResponse: TaskCreateResponse = { id: 'task-123' };
      const processingResponse: TextToMusicResponse = {
        id: 'task-123',
        status: 'processing',
        generation_stage: 'text_generated',
      };
      const completedResponse: TextToMusicResponse = {
        id: 'task-123',
        status: 'completed',
        generation_stage: 'all_audios_ready',
        audios: [
          {
            id: 'audio-1',
            audio_url: 'https://cdn.runapi.ai/public/samples/audio.mp3',
            stream_audio_url: 'https://cdn.runapi.ai/public/samples/music.mp3',
            image_url: 'https://cdn.runapi.ai/public/samples/cover.jpg',
            lyrics: '[Verse] Test lyrics',
            model_name: 'chirp-v5',
            title: 'Test Song',
            tags: ['test'],
            duration: 180.0,
          },
        ],
      };

      vi.mocked(mockHttp.request)
        .mockResolvedValueOnce(createResponse)
        .mockResolvedValueOnce(processingResponse)
        .mockResolvedValueOnce(completedResponse);

      const textToMusic = new TextToMusic(mockHttp);
      const result = await textToMusic.run({
        vocal_mode: 'auto_lyrics',
        prompt: 'Test music',
        model: 'suno-v6',
      });

      expect(result.status).toBe('completed');
      expect(result.audios).toHaveLength(1);
    });
  });
});

describe('raw log retention responses', () => {
  it('decodes media with cleared ids and deleted lyrics through resources', async (ctx) => {
    const musicUrl = new URL('../../../../../testdata/raw-log-retention-music.json', import.meta.url);
    const lyricsUrl = new URL('../../../../../testdata/raw-log-retention-lyrics.json', import.meta.url);
    if (!existsSync(musicUrl) || !existsSync(lyricsUrl)) {
      ctx.skip();
      return;
    }
    const music = JSON.parse(readFileSync(musicUrl, 'utf8'));
    const lyrics = JSON.parse(readFileSync(lyricsUrl, 'utf8'));
    const http = { request: vi.fn().mockResolvedValueOnce(music).mockResolvedValueOnce(lyrics) };
    const result = await new TextToMusic(http).get('retained-music');
    expect(result.audios?.[0]).toEqual({ id: '', audio_url: 'https://file.runapi.ai/retained-track', duration: 42 });
    const { GenerateLyrics } = await import('../../src/resources/generate-lyrics');
    const deleted = await new GenerateLyrics(http).get('deleted-lyrics');
    expect(deleted).toEqual({ id: 'deleted-lyrics', status: 'completed', payload_retained: false });
  });
});
