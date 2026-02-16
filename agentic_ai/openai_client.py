import openai

class OpenAIClient:
    def __init__(self, api_key):
        self.api_key = api_key
        openai.api_key = self.api_key

    def get_completion(self, prompt):
        response = openai.Completion.create(
            engine="davinci",
            prompt=prompt,
            max_tokens=100
        )
        return response.choices[0].text.strip()

# Example usage:
if __name__ == "__main__":
    ai_client = OpenAIClient("your_openai_api_key")
    response = ai_client.get_completion("Hello, what is the weather today?")
    print(response)