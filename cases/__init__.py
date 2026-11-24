from dataclasses import dataclass, field
from importlib import import_module
from pathlib import Path


@dataclass(frozen=True)
class Case:
    number: int
    module: str
    priority: str
    method: str
    path: str
    case_id: str
    query: tuple[tuple[str, str | int], ...] = ()
    expected: tuple[int, int | None] | None = None
    expected_fields: dict[str, object] = field(default_factory=dict)
    skip_reason: str = ""
    title: str = ""
    precondition: str = ""
    steps: str = ""
    inputs: str = ""
    expected_text: str = ""
    kind: str = ""
    requires_write: bool = False
    fixture: str = ""
    authorization: bool = True
    auth_key: str = "AUTH"

    @property
    def label(self):
        return f"{self.number:02d} {self.case_id}"


CASES = tuple(sorted(
    (case for path in Path(__file__).parent.glob("activity_*/*.py")
     for case in import_module(f".{path.parent.name}.{path.stem}", __name__).CASES),
    key=lambda case: case.number,
)) + import_module(".topup.normal_cases", __name__).CASES
CASES = tuple(sorted(CASES, key=lambda case: case.number))


def select_cases(mode, *, module=None, case=None, priority=None):
    filters = (module, case, priority)
    if mode not in ("partial", "main", "full"):
        raise ValueError("无效的运行模式")
    if mode == "partial" and not any(v is not None for v in filters):
        raise ValueError("局部模式至少需要一个筛选项：--module、--case 或 --priority")
    if mode != "partial" and any(v is not None for v in filters):
        raise ValueError("只有局部模式可以使用筛选项")
    selected = tuple(
        item for item in CASES
        if (mode != "main" or item.kind == "正常流程")
        and (module is None or module in (item.module, item.module.removeprefix("活动-")))
        and (case is None or case == item.case_id or case == str(item.number))
        and (priority is None or priority == item.priority)
    )
    if not selected:
        raise ValueError("未匹配到用例")
    return selected
