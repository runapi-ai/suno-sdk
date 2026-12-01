"""Suno text_to_speech resource."""

from __future__ import annotations

from typing import Any, Optional

from runapi.core import Resource, RequestOptions

from ..types import CompletedTextToSpeechResponse, TextToSpeechResponse


class TextToSpeech(Resource):
    """Generate spoken audio from a description or an exact script."""

    ENDPOINT = "/api/v1/suno/text_to_speech"

    RESPONSE_CLASS = TextToSpeechResponse
    COMPLETED_RESPONSE_CLASS = CompletedTextToSpeechResponse

    def run(self, options: Optional[RequestOptions] = None, **params: Any) -> Any:
        """Generate spoken audio and poll until it completes.

        Args:
            **params: text-to-speech parameters.

        Returns:
            The completed (narrowed) response.
        """
        task = self.create(options=options, **params)
        return self._poll_until_complete(lambda: self.get(task.id, options=options))

    def create(self, options: Optional[RequestOptions] = None, **params: Any) -> Any:
        """Create a text-to-speech task and return immediately with an id.

        Args:
            **params: text-to-speech parameters.

        Returns:
            The task creation result with an id.
        """
        compacted = self._compact_params(params)
        return self._request("post", self.ENDPOINT, body=compacted, options=options)

    def get(self, id: str, options: Optional[RequestOptions] = None) -> Any:
        """Fetch the current status of a text-to-speech task.

        Args:
            id: The task id returned by ``create``.

        Returns:
            The current task status.
        """
        return self._request("get", f"{self.ENDPOINT}/{id}", options=options)
