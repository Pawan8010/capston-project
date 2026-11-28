from app.services.chat_service import ChatService, answer_with_fallback


def test_chat_service_falls_back_without_key():
    response, source = answer_with_fallback(
        text="milk yield",
        language="en",
        breed="Gir",
        service=ChatService(api_key=""),
    )

    assert source == "fallback"
    assert "Gir" in response


class _FakeGeminiResult:
    text = "Use clean water, balanced fodder, and call a vet for urgent symptoms."


class _FakeGeminiChat:
    def send_message(self, prompt):
        return _FakeGeminiResult()


class _FakeGeminiClient:
    def start_chat(self, history=None):
        return _FakeGeminiChat()


def test_chat_service_returns_mocked_gemini_response():
    service = ChatService(client=_FakeGeminiClient(), api_key="test")

    response, source = answer_with_fallback(
        text="care advice",
        language="en",
        breed="Jersey",
        service=service,
    )

    assert source == "gemini"
    assert "balanced fodder" in response
