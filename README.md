# Лабораторная работа № 16 — Интеграция симулятора в пайплайн (SITL)

**Выполнил:** Джараян Арег. **Базовый уровень, вариант № 4:** Webots R2025a, робот e-puck, движение по квадрату.

В проекте создан простой мир Webots и Python-контроллер, который выполняет четыре отрезка движения с поворотами на 90°. Второй контроллер (Supervisor) наблюдает за положением робота в симуляции, считает длину траектории, время и ошибку возврата к стартовой точке.

## Как работает CI/CD

1. GitHub Actions проверяет Python-код и наличие файлов мира.
2. Загружает контейнер с Webots R2025a.
3. При обычном push запускает кинематическую Python SITL-модель движения по квадрату. Полный Webots через Xvfb можно отдельно запустить вручную с параметром run_webots=true; на GitHub runner такой запуск пока не проходит.
4. Проверяет, что программная модель завершила маршрут из четырёх сторон и вернулась к старту.
5. Сохраняет `metrics.json`, `trajectory.csv`, `simulator.log` в артефакте `sitl-kinematic-report`. Для ручной проверки Webots сохраняется отдельный `sitl-webots-report`.
6. Завершает запуск с ошибкой при недостижении цели или превышении порогов.

## Файлы

- `worlds/square.wbt` — площадка и модель e-puck;
- `controllers/square_controller/square_controller.py` — движение по квадрату;
- `controllers/assessor/assessor.py` — сбор измеренных в Webots координат и метрик;
- `scripts/check_metrics.py` — Quality Gate для метрик;
- `tests/test_config.py` — три простые проверки проекта;
- `scripts/kinematic_sitl.py` — кинематическая SITL-модель с проверкой квадрата.\n- `.github/workflows/sitl.yml` — GitHub Actions, обычная проверка и отдельный экспериментальный Webots.

Для воспроизведения нужен Docker: `docker run --rm --shm-size=1g -v "$PWD:/workspace" -w /workspace --entrypoint bash cyberbotics/webots:R2025a-ubuntu22.04 -lc 'xvfb-run -a webots --batch --mode=fast --no-rendering --stdout --stderr worlds/square.wbt'`.

[Открыть GitHub Actions](https://github.com/aregdz/16lab/actions)

**Примечание:** тест выполняется в программной симуляции Webots, а не на физическом роботе. Вариант не требует ROS 2: контроллер Webots управляет приводами напрямую.

## Результаты CI (02.12.2026)

[Успешный запуск модели](https://github.com/aregdz/16lab/actions/runs/46864836607): 3 теста пройдены, 4 стороны квадрата завершены, 1,0 м за 14,903 с, ошибка возвращения 0 м, Quality Gate PASS. Артефакт `sitl-kinematic-report` создан. Это **кинематическая модель**, не запуск движка Webots. Попытки headless-запуска Webots [в отдельном запуске](https://github.com/aregdz/16lab/actions/runs/46863938940) завершились без метрик (тайм-аут).
