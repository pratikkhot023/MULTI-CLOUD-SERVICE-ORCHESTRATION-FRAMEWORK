"""Utilities to parse YANG service definitions into Python dictionaries."""
from __future__ import annotations

from pathlib import Path
from typing import Any, Dict

from pyang import repository, context, statements

from backend.src.utils.logger import logger


class YangParserError(Exception):
    """Custom exception for parser failures."""


class YangParser:
    """Parse YANG documents into normalized dictionaries."""

    def __init__(self, model_dir: Path | None = None) -> None:
        self.model_dir = model_dir or Path(__file__).resolve().parent / "models"
        self.repo = repository.FileRepository(str(self.model_dir))

    def parse(self, yang_file: str) -> Dict[str, Any]:
        """Return dictionary for given YANG file."""
        model_path = self.model_dir / yang_file
        if not model_path.exists():
            raise YangParserError(f"YANG file {yang_file} not found")

        ctx = context.Context(self.repo)
        try:
            module = ctx.add_module(yang_file, model_path.read_text())
            ctx.validate()
        except statements.ParseError as exc:  # type: ignore[attr-defined]
            logger.exception("Failed to parse YANG", exc_info=exc)
            raise YangParserError("Invalid YANG provided") from exc

        return self._to_dict(module)

    def _to_dict(self, module: statements.Statement) -> Dict[str, Any]:
        """Convert module statements into nested dictionary."""
        data: Dict[str, Any] = {}
        for child in module.i_children:  # type: ignore[attr-defined]
            if child.keyword == "container" and child.arg == "vnf-spec":
                data[child.arg] = self._container_to_dict(child)
        if not data:
            raise YangParserError("vnf-spec container missing in model")
        return data

    def _container_to_dict(self, container: statements.Statement) -> Dict[str, Any]:
        payload: Dict[str, Any] = {}
        for stmt in container.i_children:  # type: ignore[attr-defined]
            if stmt.keyword == "leaf":
                payload[stmt.arg] = self._leaf_metadata(stmt)
            elif stmt.keyword == "container":
                payload[stmt.arg] = self._container_to_dict(stmt)
        return payload

    @staticmethod
    def _leaf_metadata(leaf_stmt: statements.Statement) -> Dict[str, Any]:
        metadata: Dict[str, Any] = {"type": leaf_stmt.search_one("type").arg}
        default_stmt = leaf_stmt.search_one("default")
        if default_stmt is not None:
            metadata["default"] = default_stmt.arg
        enum_values = leaf_stmt.search("enum")
        if enum_values:
            metadata["enum"] = [enum.arg for enum in enum_values]
        description_stmt = leaf_stmt.search_one("description")
        if description_stmt is not None:
            metadata["description"] = description_stmt.arg
        return metadata


def parse_vnf_model(filename: str = "vnf.yang") -> Dict[str, Any]:
    """Helper to parse default VNF model."""
    parser = YangParser()
    return parser.parse(filename)


if __name__ == "__main__":
    print(parse_vnf_model())
