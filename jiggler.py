#!/usr/bin/env python3
"""Mueve el mouse en círculos concéntricos fluidos para evitar el modo reposo/sleep."""

import argparse
import math
import time

from pynput.mouse import Controller

mouse = Controller()


def move_in_concentric_circles(radius, duration, rings=3, fps=60):
    """Dibuja `rings` círculos concéntricos (de chico a grande) durante `duration` segundos,
    centrados en la posición actual del mouse."""
    center_x, center_y = mouse.position
    interval = 1.0 / fps
    steps = max(int(duration * fps), 1)
    angular_speed = 2 * math.pi * rings  # radianes totales a recorrer

    for i in range(steps + 1):
        t = i / steps  # progreso 0..1
        angle = t * angular_speed
        current_radius = radius * t  # crece de 0 hasta `radius` -> efecto concéntrico
        x = center_x + current_radius * math.cos(angle)
        y = center_y + current_radius * math.sin(angle)
        mouse.position = (x, y)
        time.sleep(interval)

    mouse.position = (center_x, center_y)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--radius", type=float, default=100, help="Radio máximo en píxeles (default: 100)")
    parser.add_argument("--duration", type=float, default=5, help="Segundos de movimiento por ciclo (default: 5)")
    parser.add_argument("--delay", type=float, default=30, help="Segundos de espera entre ciclos (default: 30)")
    parser.add_argument("--rings", type=int, default=3, help="Número de círculos concéntricos por ciclo (default: 3)")
    parser.add_argument("--fps", type=int, default=60, help="Fluidez del movimiento, pasos por segundo (default: 60)")
    args = parser.parse_args()

    print("Jiggler activo. Ctrl+C para detener.")
    print(f"radio={args.radius}px duración={args.duration}s delay={args.delay}s anillos={args.rings}")

    try:
        while True:
            move_in_concentric_circles(args.radius, args.duration, args.rings, args.fps)
            time.sleep(args.delay)
    except KeyboardInterrupt:
        print("\nDetenido.")


if __name__ == "__main__":
    main()
