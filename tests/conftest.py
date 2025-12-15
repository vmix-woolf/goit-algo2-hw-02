import sys
from pathlib import Path

# Додаємо корінь проєкту в sys.path,
# щоб pytest коректно знаходив пакети
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))
