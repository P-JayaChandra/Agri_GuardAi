"""Model version management and active model registry for AgriGuard AI."""

from typing import Dict, List, Optional


class ModelRegistry:
    """In-memory registry for tracking AI model versions and active deployments."""

    def __init__(self) -> None:
        self._models: Dict[str, Dict[str, Dict[str, object]]] = {}
        self._active: Dict[str, str] = {}

    def register(
        self,
        model_name: str,
        version: str,
        metrics: Optional[Dict[str, float]] = None,
        activate: bool = False,
    ) -> None:
        """Register a model version with optional evaluation metrics."""
        versions = self._models.setdefault(model_name, {})
        versions[version] = {"version": version, "metrics": metrics or {}}
        if activate or model_name not in self._active:
            self._active[model_name] = version

    def set_active(self, model_name: str, version: str) -> None:
        """Switch active version for `model_name`."""
        if model_name not in self._models or version not in self._models[model_name]:
            raise KeyError(f"Model {model_name}:{version} is not registered")
        self._active[model_name] = version

    def get_active(self, model_name: str) -> Optional[Dict[str, object]]:
        """Return metadata for the active version of `model_name`."""
        version = self._active.get(model_name)
        if version is None:
            return None
        return self._models[model_name][version]

    def list_versions(self, model_name: str) -> List[str]:
        """List all registered versions for `model_name`."""
        return list(self._models.get(model_name, {}).keys())
