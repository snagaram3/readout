"""
Content summarization using Claude API
"""

from anthropic import Anthropic


class Summarizer:
    """Generates accurate summaries using Claude API"""

    def __init__(self, api_key):
        self.client = Anthropic(api_key=api_key)
        self.model = "claude-sonnet-4-5-20250929"

    def summarize(self, content, max_tokens=300):
        """
        Generate a concise, accurate summary of the content.

        Args:
            content: The text content to summarize
            max_tokens: Maximum length of summary

        Returns:
            A concise TL;DR summary
        """
        try:
            # Prepare the prompt
            prompt = f"""Please provide a clear, concise TL;DR summary of the following content.

CRITICAL INSTRUCTIONS:
- Be accurate and factual - do not make assumptions or add information not present in the content
- Keep it concise - 2-4 bullet points maximum
- Focus on the main points and key takeaways
- Do not hallucinate or infer information not explicitly stated
- If the content is unclear or insufficient, say so rather than guessing

Content to summarize:

{content[:15000]}"""  # Limit content length to avoid token limits

            # Call Claude API
            message = self.client.messages.create(
                model=self.model,
                max_tokens=max_tokens,
                temperature=0,  # Use temperature 0 for maximum accuracy
                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ]
            )

            # Extract the summary from the response
            summary = message.content[0].text

            return summary.strip()

        except Exception as e:
            return f"Error generating summary: {str(e)}"
