# Лабораторная работа № 16 — Интеграция симулятора в пайплайн (SITL)

**Выполнил:** Джараян Арег. **Базовый уровень, вариант № 4:** Webots R2025a, робот e-puck, движение по квадрату.

В проекте создан простой мир Webots и Python-контроллер, который выполняет четыре отрезка движения с поворотами на 90°. Второй контроллер (Supervisor) наблюдает за положением робота в симуляции, считает длину траектории, время и ошибку возврата к стартовой точке.

## Как работает CI/CD

1. GitHub Actions проверяет Python-код и наличие файлов мира.
2. Загружает контейнер с Webots R2025a.
3. Запускает Webots без графического интерфейса через Xvfb (headless).
4. Проверяет, что робот завершил маршрут из четырёх сторон.
5. Сохраняет результаты `metrics.json`, `trajectory.csv`, `webots.log` в артефакте `sitl-webots-report`.
6. Завершает запуск с ошибкой при недостижении цели или превышении порогов.

## Файлы

- `worlds/square.wbt` — площадка и модель e-puck;
- `controllers/square_controller/square_controller.py` — движение по квадрату;
- `controllers/assessor/assessor.py` — сбор измеренных в Webots координат и метрик;
- `scripts/check_metrics.py` — Quality Gate для метрик;
- `tests/test_config.py` — три простые проверки проекта;
- `.github/workflows/sitl.yml` — GitHub Actions.

Для воспроизведения нужен Docker: `docker run --rm --shm-size=1g -v "$PWD:/workspace" -w /workspace --entrypoint bash cyberbotics/webots:R2025a-ubuntu22.04 -lc 'xvfb-run -a webots --batch --mode=fast --no-rendering --stdout --stderr worlds/square.wbt'`.

[Открыть GitHub Actions](https://github.com/aregdz/16lab/actions)

**Примечание:** тест выполняется в программной симуляции Webots, а не на физическом роботе. Вариант не требует ROS 2: контроллер Webots управляет приводами напрямую.
