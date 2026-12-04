"""Physics formula definitions, validation, and calculation steps."""

from dataclasses import dataclass
import math


GRAVITY = 9.81


@dataclass(frozen=True)
class Variable:
    name: str
    symbol: str
    unit: str
    meaning: str
    signed: bool = False
    zero_allowed: bool = True


@dataclass(frozen=True)
class Formula:
    key: str
    category: str
    name: str
    equation: str
    target: Variable
    inputs: tuple[Variable, ...]
    description: str
    example: tuple[float, ...]
    operation: str


def v(name, symbol, unit, meaning, signed=False, zero_allowed=True):
    return Variable(name, symbol, unit, meaning, signed, zero_allowed)


VARIABLES = {
    "distance": v("Distance", "d", "m", "length traveled"),
    "time": v("Time", "t", "s", "elapsed time"),
    "speed": v("Speed", "v", "m/s", "distance traveled per unit time"),
    "velocity": v("Velocity", "v", "m/s", "velocity; sign indicates direction", signed=True),
    "initial_velocity": v("Initial velocity", "u", "m/s", "velocity at the start", signed=True),
    "final_velocity": v("Final velocity", "v", "m/s", "velocity at the end", signed=True),
    "acceleration": v("Acceleration", "a", "m/s²", "rate of change of velocity", signed=True),
    "mass": v("Mass", "m", "kg", "amount of matter", zero_allowed=False),
    "force": v("Force", "F", "N", "net force; sign indicates direction", signed=True),
    "weight": v("Weight", "W", "N", "gravitational force magnitude", zero_allowed=False),
    "work": v("Work", "W", "J", "energy transferred by a force", signed=True),
    "power": v("Power", "P", "W", "rate of energy transfer", signed=True),
    "kinetic_energy": v("Kinetic energy", "KE", "J", "energy of motion"),
    "potential_energy": v("Gravitational potential energy", "GPE", "J", "energy due to height", signed=True),
    "height": v("Height", "h", "m", "vertical displacement relative to the chosen reference", signed=True),
    "voltage": v("Voltage", "V", "V", "electric potential difference", signed=True),
    "current": v("Current", "I", "A", "electric charge flow", signed=True),
    "resistance": v("Resistance", "R", "Ω", "opposition to current", zero_allowed=False),
    "electrical_power": v("Electrical power", "P", "W", "rate of electrical energy transfer", signed=True),
    "energy": v("Electrical energy", "E", "J", "energy transferred electrically", signed=True),
    "volume": v("Volume", "V", "m³", "space occupied", zero_allowed=False),
    "density": v("Density", "ρ", "kg/m³", "mass per unit volume", zero_allowed=False),
    "area": v("Area", "A", "m²", "surface area", zero_allowed=False),
    "pressure": v("Pressure", "p", "Pa", "force per unit area", signed=True),
}


def make(key, category, name, equation, target, input_keys, description, example, operation):
    return Formula(key, category, name, equation, VARIABLES[target],
                   tuple(VARIABLES[item] for item in input_keys), description, example, operation)


CATEGORIES = {
    "Motion": "Describes position changes and how velocity changes over time.",
    "Force": "Relates forces to motion and gravitational weight.",
    "Work, Energy & Power": "Connects force, displacement, energy, and transfer rate.",
    "Electricity": "Relates electrical potential, current, resistance, power, and energy.",
    "Density & Pressure": "Describes mass per volume and force distributed over area.",
}


FORMULAS = (
    make("speed", "Motion", "Speed", "v = d / t", "speed", ("distance", "time"), "Average speed uses distance traveled divided by elapsed time.", (100, 20), "distance / time"),
    make("distance", "Motion", "Distance", "d = v × t", "distance", ("speed", "time"), "Distance is speed multiplied by elapsed time.", (5, 20), "speed * time"),
    make("time", "Motion", "Time", "t = d / v", "time", ("distance", "speed"), "Elapsed time is distance divided by constant speed.", (100, 5), "distance / speed"),
    make("acceleration", "Motion", "Acceleration", "a = (v − u) / t", "acceleration", ("final_velocity", "initial_velocity", "time"), "Acceleration is the signed change in velocity per unit time.", (20, 0, 4), "(final_velocity - initial_velocity) / time"),
    make("final_velocity", "Motion", "Final velocity", "v = u + a × t", "final_velocity", ("initial_velocity", "acceleration", "time"), "For constant acceleration, final velocity equals initial velocity plus the velocity change.", (2, 3, 4), "initial_velocity + acceleration * time"),
    make("force", "Force", "Force", "F = m × a", "force", ("mass", "acceleration"), "Newton’s second law gives net force from mass and signed acceleration.", (5, 2), "mass * acceleration"),
    make("mass", "Force", "Mass", "m = |F| / |a|", "mass", ("force", "acceleration"), "Mass is force divided by acceleration magnitude; force and acceleration must be nonzero.", (10, 2), "force / acceleration"),
    make("force_acceleration", "Force", "Acceleration", "a = F / m", "acceleration", ("force", "mass"), "Newton’s second law gives acceleration from net force and mass.", (10, 5), "force / mass"),
    make("weight", "Force", "Weight", "W = m × g", "weight", ("mass",), f"Weight is the gravitational force magnitude using g = {GRAVITY} m/s².", (2,), "mass * gravity"),
    make("work", "Work, Energy & Power", "Work", "W = |F| × |d|", "work", ("force", "distance"), "Assumes constant force parallel to displacement; uses force and distance magnitudes.", (10, 3), "force * distance"),
    make("power", "Work, Energy & Power", "Power", "P = W / t", "power", ("work", "time"), "Average power is work transferred divided by elapsed time.", (60, 3), "work / time"),
    make("kinetic_energy", "Work, Energy & Power", "Kinetic energy", "KE = ½ × m × v²", "kinetic_energy", ("mass", "speed"), "Kinetic energy uses the speed magnitude, so direction does not affect the result.", (2, 3), "0.5 * mass * speed**2"),
    make("potential_energy", "Work, Energy & Power", "Gravitational potential energy", "GPE = m × g × h", "potential_energy", ("mass", "height"), f"Change in gravitational potential energy uses signed vertical height and g = {GRAVITY} m/s².", (2, 5), "mass * gravity * height"),
    make("voltage", "Electricity", "Voltage", "V = I × R", "voltage", ("current", "resistance"), "Ohm’s law gives voltage from current and resistance.", (2, 6), "current * resistance"),
    make("current", "Electricity", "Current", "I = V / R", "current", ("voltage", "resistance"), "Ohm’s law gives current from voltage and resistance.", (12, 3), "voltage / resistance"),
    make("resistance", "Electricity", "Resistance", "R = V / I", "resistance", ("voltage", "current"), "Ohm’s law gives resistance from voltage and current.", (12, 3), "voltage / current"),
    make("electrical_power", "Electricity", "Electrical power", "P = V × I", "electrical_power", ("voltage", "current"), "Electrical power is voltage multiplied by current.", (12, 2), "voltage * current"),
    make("electrical_energy", "Electricity", "Electrical energy", "E = P × t", "energy", ("electrical_power", "time"), "Electrical energy transferred is power multiplied by elapsed time.", (24, 5), "electrical_power * time"),
    make("density", "Density & Pressure", "Density", "ρ = m / V", "density", ("mass", "volume"), "Density is mass divided by volume.", (10, 2), "mass / volume"),
    make("pressure", "Density & Pressure", "Pressure", "p = |F| / A", "pressure", ("force", "area"), "Pressure is force magnitude distributed over an area.", (100, 2), "force / area"),
)

FORMULA_BY_KEY = {formula.key: formula for formula in FORMULAS}


class PhysicsInputError(ValueError):
    """A friendly, student-facing input or physics validation error."""


def format_number(value):
    """Format a value for display without changing the stored calculation."""
    return f"{value:.10g}"


def solve(formula_key, raw_values):
    """Validate input values and return accurate result plus worked steps."""
    if formula_key not in FORMULA_BY_KEY:
        raise PhysicsInputError("Please select a supported formula.")
    formula = FORMULA_BY_KEY[formula_key]
    values = {}
    for variable in formula.inputs:
        raw = raw_values.get(variable.symbol)
        if raw is None or str(raw).strip() == "":
            raise PhysicsInputError(f"Enter a value for {variable.name} ({variable.unit}).")
        try:
            value = float(raw)
        except (TypeError, ValueError):
            raise PhysicsInputError(f"{variable.name} must be a number, using {variable.unit}.") from None
        if not math.isfinite(value):
            raise PhysicsInputError(f"{variable.name} must be a finite number.")
        if not variable.signed and value < 0:
            raise PhysicsInputError(f"{variable.name} cannot be negative.")
        if not variable.zero_allowed and value == 0:
            raise PhysicsInputError(f"{variable.name} must be greater than zero.")
        values[variable.symbol] = value

    denominator_symbols = {
        "speed": ("t",), "time": ("v",), "acceleration": ("t",),
        "mass": ("a",), "force_acceleration": ("m",), "power": ("t",),
        "current": ("R",), "resistance": ("I",),
        "density": ("V",), "pressure": ("A",),
    }.get(formula.key, ())
    for symbol in denominator_symbols:
        if values[symbol] == 0:
            denominator = next(item for item in formula.inputs if item.symbol == symbol)
            raise PhysicsInputError(f"{denominator.name} cannot be zero in this calculation.")

    result = calculate(formula, values)
    if not math.isfinite(result):
        raise PhysicsInputError("These values do not produce a finite result.")
    given = "\n".join(f"{item.name} ({item.symbol}) = {format_number(values[item.symbol])} {item.unit}" for item in formula.inputs)
    substitution = substitution_for(formula, values)
    calculation = calculation_for(formula, values, result)
    explanation = explanation_for(formula, result)
    return {
        "formula": formula,
        "values": values,
        "result": result,
        "given": given,
        "substitution": substitution,
        "calculation": calculation,
        "explanation": explanation,
    }


def calculate(formula, values):
    if formula.key == "mass":
        if values["a"] == 0:
            raise PhysicsInputError("Acceleration cannot be zero when calculating mass.")
        if values["F"] * values["a"] < 0:
            raise PhysicsInputError("Force and acceleration must point in the same direction for positive mass.")
        return abs(values["F"] / values["a"])
    operations = {
        "speed": lambda: values["d"] / values["t"],
        "distance": lambda: values["v"] * values["t"],
        "time": lambda: values["d"] / values["v"],
        "acceleration": lambda: (values["v"] - values["u"]) / values["t"],
        "final_velocity": lambda: values["u"] + values["a"] * values["t"],
        "force": lambda: values["m"] * values["a"],
        "force_acceleration": lambda: values["F"] / values["m"],
        "weight": lambda: values["m"] * GRAVITY,
        "work": lambda: abs(values["F"]) * abs(values["d"]),
        "power": lambda: values["W"] / values["t"],
        "kinetic_energy": lambda: 0.5 * values["m"] * values["v"] ** 2,
        "potential_energy": lambda: values["m"] * GRAVITY * values["h"],
        "voltage": lambda: values["I"] * values["R"],
        "current": lambda: values["V"] / values["R"],
        "resistance": lambda: values["V"] / values["I"],
        "electrical_power": lambda: values["V"] * values["I"],
        "electrical_energy": lambda: values["P"] * values["t"],
        "density": lambda: values["m"] / values["V"],
        "pressure": lambda: abs(values["F"]) / values["A"],
    }
    try:
        return operations[formula.key]()
    except ZeroDivisionError:
        raise PhysicsInputError("The denominator must not be zero.") from None
    except OverflowError:
        raise PhysicsInputError("These values are too large to calculate. Please check your values and try again.") from None


def substitution_for(formula, values):
    rendered = [
        f"{format_number(values[item.symbol])} {item.unit}"
        for item in formula.inputs
    ]
    if formula.key == "acceleration":
        return f"a = ({rendered[0]} − ({rendered[1]})) / {rendered[2]}"
    if formula.key == "final_velocity":
        return f"v = {rendered[0]} + ({rendered[1]} × {rendered[2]})"
    if formula.key == "mass":
        return f"m = |{rendered[0]}| / |{rendered[1]}|"
    if formula.key == "weight":
        return f"W = {rendered[0]} × {format_number(GRAVITY)} m/s²"
    if formula.key == "potential_energy":
        return f"GPE = {rendered[0]} × {format_number(GRAVITY)} m/s² × ({rendered[1]})"
    if formula.key == "work":
        return f"W = |{rendered[0]}| × |{rendered[1]}|"
    if formula.key == "kinetic_energy":
        return f"KE = ½ × {rendered[0]} × ({rendered[1]})²"
    if formula.key == "pressure":
        return f"p = |{rendered[0]}| / {rendered[1]}"
    input_symbols = [item.symbol for item in formula.inputs]
    input_expression = formula.equation.split("=", 1)[1].strip()
    for symbol, value in zip(input_symbols, rendered):
        input_expression = input_expression.replace(symbol, value)
    return f"{formula.target.symbol} = {input_expression}"


def calculation_for(formula, values, result):
    number = lambda symbol: format_number(values[symbol])
    variables = {variable.symbol: variable for variable in formula.inputs}
    measure = lambda symbol: f"{number(symbol)} {variables[symbol].unit}"
    answer = f"{formula.target.symbol} = {format_number(result)} {formula.target.unit}"
    calculations = {
        "speed": lambda: f"v = {measure('d')} / {measure('t')}\n{answer}",
        "distance": lambda: f"d = {measure('v')} × {measure('t')}\n{answer}",
        "time": lambda: f"t = {measure('d')} / {measure('v')}\n{answer}",
        "acceleration": lambda: f"v − u = {measure('v')} − ({measure('u')}) = {format_number(values['v'] - values['u'])} m/s\n"
        f"a = {format_number(values['v'] - values['u'])} m/s / {measure('t')}\n{answer}",
        "final_velocity": lambda: f"a × t = {measure('a')} × {measure('t')} = {format_number(values['a'] * values['t'])} m/s\n"
        f"v = {measure('u')} + {format_number(values['a'] * values['t'])} m/s\n{answer}",
        "force": lambda: f"F = {measure('m')} × ({measure('a')})\n{answer}",
        "mass": lambda: f"m = |{measure('F')}| / |{measure('a')}|\n{answer}",
        "force_acceleration": lambda: f"a = {measure('F')} / {measure('m')}\n{answer}",
        "weight": lambda: f"W = {measure('m')} × {format_number(GRAVITY)} m/s²\n{answer}",
        "work": lambda: f"W = |{measure('F')}| × |{measure('d')}|\n{answer}",
        "power": lambda: f"P = {measure('W')} / {measure('t')}\n{answer}",
        "kinetic_energy": lambda: f"v² = ({measure('v')})² = {format_number(values['v'] ** 2)} m²/s²\n"
        f"KE = 0.5 × {measure('m')} × {format_number(values['v'] ** 2)} m²/s²\n{answer}",
        "potential_energy": lambda: f"m × g = {measure('m')} × {format_number(GRAVITY)} m/s² = {format_number(values['m'] * GRAVITY)} N\n"
        f"GPE = {format_number(values['m'] * GRAVITY)} N × {measure('h')}\n{answer}",
        "voltage": lambda: f"V = {measure('I')} × {measure('R')}\n{answer}",
        "current": lambda: f"I = {measure('V')} / {measure('R')}\n{answer}",
        "resistance": lambda: f"R = {measure('V')} / {measure('I')}\n{answer}",
        "electrical_power": lambda: f"P = {measure('V')} × {measure('I')}\n{answer}",
        "electrical_energy": lambda: f"E = {measure('P')} × {measure('t')}\n{answer}",
        "density": lambda: f"ρ = {measure('m')} / {measure('V')}\n{answer}",
        "pressure": lambda: f"p = |{measure('F')}| / {measure('A')}\n{answer}",
    }
    return calculations[formula.key]()


def explanation_for(formula, result):
    name = formula.target.name.lower()
    unit = formula.target.unit
    if formula.key == "speed":
        return f"The object travels {format_number(result)} meters per second on average."
    if formula.key == "distance":
        return f"The object travels {format_number(result)} meters at the stated speed and time."
    if formula.key == "time":
        return f"The motion takes {format_number(result)} seconds at the stated distance and speed."
    if formula.key in {"acceleration", "force_acceleration"}:
        return f"The signed acceleration is {format_number(result)} m/s²; its sign indicates direction."
    if formula.key == "final_velocity":
        return f"The final velocity is {format_number(result)} m/s; the sign indicates direction."
    if formula.key == "work":
        return f"The force transfers {format_number(result)} joules of work under the parallel-force assumption."
    if formula.key == "weight":
        return f"At g = {GRAVITY} m/s², the gravitational force magnitude is {format_number(result)} newtons."
    if formula.key == "potential_energy":
        return f"The signed change in gravitational potential energy is {format_number(result)} joules."
    if formula.key == "kinetic_energy":
        return f"The object has {format_number(result)} joules of kinetic energy, based on speed magnitude."
    if formula.key == "density":
        return f"Each cubic meter has a mass of {format_number(result)} kilograms."
    if formula.key == "pressure":
        return f"The force produces a pressure magnitude of {format_number(result)} pascals."
    return f"The calculated {name} is {format_number(result)} {unit}."
