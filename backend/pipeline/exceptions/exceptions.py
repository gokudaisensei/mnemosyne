class IngestionError(Exception):
    """Base class for all ingestion-related exceptions."""

    def __init__(
        self, message: str, file_path: str | None = None, details: dict | None = None
    ):
        self.message = message
        self.file_path = file_path
        self.details = details or {}
        super().__init__(self.__str__())

    def __str__(self):
        base = f"{self.message}"
        if self.file_path:
            base += f" [file={self.file_path}]"
        if self.details:
            base += f" | details={self.details}"
        return base
