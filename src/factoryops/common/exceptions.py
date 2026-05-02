class FactoryOpsError(Exception):
    """Base exception for FactoryOps."""


class DataGenerationError(FactoryOpsError):
    """Raised when synthetic data generation fails."""


class StorageError(FactoryOpsError):
    """Raised when storage operations fail."""


class ValidationError(FactoryOpsError):
    """Raised when data validation fails."""


class TransformationError(FactoryOpsError):
    """Raised when data transformation fails."""
