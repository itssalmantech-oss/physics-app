"""Offline learning tools used by the Smart Physics Numerical Solver."""

from dataclasses import dataclass
import math

from physics_formulas import format_number


@dataclass(frozen=True)
class Conversion:
    category: str
    source: str
    target: str
    scale: float
    offset: float = 0.0

    @property
    def label(self):
        source = self.source.replace("°C", "deg C")
        target = self.target.replace("°C", "deg C")
        return f"{source} to {target}"

    @property
    def display_source(self):
        return self.source.replace("°C", "deg C")

    @property
    def display_target(self):
        return self.target.replace("°C", "deg C")


CONVERSIONS = (
    Conversion("Speed", "km/h", "m/s", 1 / 3.6),
    Conversion("Speed", "m/s", "km/h", 3.6),
    Conversion("Length", "cm", "m", 0.01),
    Conversion("Length", "m", "cm", 100),
    Conversion("Length", "mm", "m", 0.001),
    Conversion("Length", "m", "mm", 1000),
    Conversion("Mass", "g", "kg", 0.001),
    Conversion("Mass", "kg", "g", 1000),
    Conversion("Energy", "kJ", "J", 1000),
    Conversion("Energy", "J", "kJ", 0.001),
    Conversion("Time", "min", "s", 60),
    Conversion("Time", "s", "min", 1 / 60),
    Conversion("Time", "h", "s", 3600),
    Conversion("Time", "s", "h", 1 / 3600),
    Conversion("Temperature", "°C", "K", 1, 273.15),
    Conversion("Temperature", "K", "°C", 1, -273.15),
)

CONVERSION_BY_LABEL = {conversion.label: conversion for conversion in CONVERSIONS}


def convert_value(raw_value, conversion):
    """Convert a finite numeric value using the selected conversion rule."""
    try:
        value = float(raw_value)
    except (TypeError, ValueError):
        raise ValueError("Enter a valid number.") from None
    if not math.isfinite(value):
        raise ValueError("Enter a finite number.")
    converted = value * conversion.scale + conversion.offset
    if not math.isfinite(converted):
        raise ValueError("This value is too large to convert.")
    if conversion.source == "K" and value < 0:
        raise ValueError("Kelvin cannot be below absolute zero.")
    if conversion.target == "K" and converted < 0:
        raise ValueError("Temperature cannot be below absolute zero.")
    return converted


def scientific_notation(raw_value):
    """Return a finite number in standard and scientific notation."""
    try:
        value = float(raw_value)
    except (TypeError, ValueError):
        raise ValueError("Enter a valid number.") from None
    if not math.isfinite(value):
        raise ValueError("Enter a finite number.")
    return format(value, ".10g"), format(value, ".6e")


QUIZ_QUESTIONS = {
    "Beginner": (
        {
            "question": "A runner travels 100 m in 20 s. What is the average speed?",
            "options": ("2 m/s", "5 m/s", "20 m/s", "120 m/s"),
            "answer": 1,
            "explanation": "Speed = distance ÷ time = 100 ÷ 20 = 5 m/s.",
        },
        {
            "question": "What is the SI unit of force?",
            "options": ("Joule (J)", "Watt (W)", "Newton (N)", "Pascal (Pa)"),
            "answer": 2,
            "explanation": "Force is measured in newtons (N).",
        },
        {
            "question": "What is the weight of a 2 kg object near Earth? Use g = 9.81 m/s².",
            "options": ("2 N", "9.81 N", "19.62 N", "98.1 N"),
            "answer": 2,
            "explanation": "Weight = mass × g = 2 × 9.81 = 19.62 N.",
        },
        {
            "question": "Which unit measures energy?",
            "options": ("Joule (J)", "Meter (m)", "Ampere (A)", "Kilogram (kg)"),
            "answer": 0,
            "explanation": "Energy and work are measured in joules (J).",
        },
        {
            "question": "How many meters are in 250 cm?",
            "options": ("0.25 m", "2.5 m", "25 m", "2500 m"),
            "answer": 1,
            "explanation": "Divide centimeters by 100: 250 cm = 2.5 m.",
        },
    ),
    "Intermediate": (
        {
            "question": "A 5 kg object accelerates at 3 m/s². What net force acts on it?",
            "options": ("1.67 N", "8 N", "15 N", "30 N"),
            "answer": 2,
            "explanation": "Newton’s second law: F = ma = 5 × 3 = 15 N.",
        },
        {
            "question": "A 12 V supply is connected across a 4 Ω resistor. What current flows?",
            "options": ("0.33 A", "3 A", "8 A", "48 A"),
            "answer": 1,
            "explanation": "Ohm’s law: I = V ÷ R = 12 ÷ 4 = 3 A.",
        },
        {
            "question": "A 2 kg object moves at 4 m/s. What is its kinetic energy?",
            "options": ("8 J", "16 J", "24 J", "32 J"),
            "answer": 1,
            "explanation": "KE = ½mv² = 0.5 × 2 × 4² = 16 J.",
        },
        {
            "question": "A 60 N force acts over an area of 3 m². What pressure is produced?",
            "options": ("20 Pa", "57 Pa", "63 Pa", "180 Pa"),
            "answer": 0,
            "explanation": "Pressure = force ÷ area = 60 ÷ 3 = 20 Pa.",
        },
        {
            "question": "A device transfers 240 J of energy in 8 s. What is its power?",
            "options": ("30 W", "32 W", "248 W", "1920 W"),
            "answer": 0,
            "explanation": "Power = energy ÷ time = 240 ÷ 8 = 30 W.",
        },
    ),
}


def score_quiz(answers, difficulty="Beginner"):
    """Return a score and per-question feedback for a completed quiz."""
    if difficulty not in QUIZ_QUESTIONS:
        raise ValueError("Choose Beginner or Intermediate difficulty.")
    questions = QUIZ_QUESTIONS[difficulty]
    feedback = []
    score = 0
    for index, question in enumerate(questions):
        selected = answers[index] if index < len(answers) else None
        correct = selected == question["answer"]
        score += int(correct)
        feedback.append(
            {
                "selected": selected,
                "correct": correct,
                "correct_index": question["answer"],
                "explanation": question["explanation"],
            }
        )
    return {"score": score, "total": len(questions), "feedback": feedback}

