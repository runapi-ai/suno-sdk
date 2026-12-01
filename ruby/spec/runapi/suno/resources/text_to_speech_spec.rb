# frozen_string_literal: true

require "spec_helper"

RSpec.describe RunApi::Suno::Resources::TextToSpeech do
  let(:http) { instance_double(RunApi::Core::HttpClient) }
  let(:resource) { described_class.new(http) }
  let(:endpoint) { "/api/v1/suno/text_to_speech" }

  it "submits simple mode with false preserved and decodes creation" do
    params = {model: "suno-speech", custom_mode: false, prompt: "A welcome message"}
    expect(http).to receive(:request).with(:post, endpoint, body: params)
      .and_return("id" => "speech-1", "status" => "processing")
    expect(resource.create(**params).id).to eq("speech-1")
  end

  it "submits advanced mode and decodes completed tracks" do
    params = {model: "suno-speech", custom_mode: true, script: "Hello.", variety: 0, background_music: false}
    expect(http).to receive(:request).with(:post, endpoint, body: params)
      .and_return("id" => "speech-1", "status" => "processing")
    expect(http).to receive(:request).with(:get, "#{endpoint}/speech-1")
      .and_return("id" => "speech-1", "status" => "completed", "audios" => [{"id" => "audio-1", "audio_url" => "https://file.runapi.ai/speech.mp3", "duration" => 2.5}])
    result = resource.run(**params)
    expect(result).to be_a(RunApi::Suno::Types::CompletedTextToSpeechResponse)
    expect(result.audios.first.audio_url).to eq("https://file.runapi.ai/speech.mp3")
    expect(result.audios.first.duration).to eq(2.5)
  end
end
