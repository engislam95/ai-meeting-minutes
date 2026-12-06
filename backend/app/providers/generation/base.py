from abc import ABC, abstractmethod


class GenerationProvider(ABC):

    @abstractmethod
    def generate(self, transcript: str) -> str:
        """
        Generate meeting minutes from a transcript.

        Returns:
            Generated meeting minutes as text.
        """
        pass