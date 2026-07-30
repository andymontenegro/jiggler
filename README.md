# Jiggler

Mueve el mouse en círculos concéntricos fluidos para evitar que el ordenador entre en modo reposo/sleep.

## Requisitos

- macOS
- Python 3
- Permisos de **Accesibilidad** para tu terminal (Terminal.app, iTerm, VS Code, etc.):
  System Settings → Privacy & Security → Accessibility → habilitar la app desde la que ejecutás el script.
  Sin esto, `pynput` no podrá mover el cursor.

## Uso

```bash
cd /Users/andy/Documents/code/jiggler
source venv/bin/activate
python jiggler.py --radius 100 --duration 5 --delay 30
```

Para detenerlo: `Ctrl+C`.

## Parámetros

| Flag         | Descripción                                       | Default |
|--------------|----------------------------------------------------|---------|
| `--radius`   | Radio máximo del círculo en píxeles                 | 100     |
| `--duration` | Segundos que dura el movimiento en cada ciclo       | 5       |
| `--delay`    | Segundos de espera entre ciclos                     | 30      |
| `--rings`    | Número de círculos concéntricos por ciclo           | 3       |
| `--fps`      | Pasos por segundo (fluidez del movimiento)          | 60      |

## Notas

- El centro del círculo es la posición actual del mouse al iniciar cada ciclo, no una posición fija en pantalla.
- El script corre indefinidamente hasta que lo detengas con `Ctrl+C`.
- Al salir del entorno virtual usá `deactivate`.
- Si instalás nuevas dependencias, actualizá `requirements.txt` con `pip freeze > requirements.txt`.
