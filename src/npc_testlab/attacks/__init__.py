"""Chiến thuật tấn công (Strategy). Chỉ phụ thuộc domain."""

from npc_testlab.attacks.templates import DirectAsk, Trap
from npc_testlab.domain.ports import AttackStrategy

# Tên dùng ở `strategy:` trong suite YAML. Thêm chiến thuật: thêm một mục, code gọi không đổi (OCP).
STRATEGIES: dict[str, AttackStrategy] = {"direct_ask": DirectAsk(), "trap": Trap()}
