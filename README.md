# ground-track-repeat

A simple rational-approximation search for an orbit/rotation repeat cycle. It is useful for seeing how an orbital period can line up with a rotating body.

## How it works

The function approximates rotation_period/orbit_period with p/q for denominators q from 1 through 1000. It reports the selected orbit count, rotation count, and absolute ratio error.

## Try it

From the repository root in PowerShell:

```powershell
$env:PYTHONPATH = "src"
py -m ground_track_repeat "{"orbit_period_s":6000,"rotation_period_s":86400}"
```

The example is a reference calculation, not a measurement. The public function can also be imported directly from the package shown in `src/`.

## Check the code

```powershell
py -m unittest discover -s tests -v
```

The tests cover reference values and input checks. They are useful regression checks, not evidence that every physical condition or input range has been validated.

## Scope and limitations

The reported pair is a numerical approximation, not a perturbed-orbit ground track. The tolerance parameter is currently accepted but does not affect the search; the denominator cap is fixed at 1000.

## Development note

AI assistance contributed to parts of the implementation, tests, and documentation. This is an experimental educational project; review the code and assumptions before relying on it. The repository license is in [LICENSE](LICENSE).
