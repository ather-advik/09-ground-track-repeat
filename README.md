# ground-track-repeat

Estimate days and revolutions for an orbit to repeat a rotating-body ground track.

Category: Aerospace. Experimental educational software; AI assistance was used.

## Run

`python -m unittest discover -s tests -v`

From the repository root in PowerShell, run:

```powershell
$env:PYTHONPATH = "src"
py -m unittest discover -s tests -v
```

Import the project-specific `solve` function from the package named in its source folder. The test file contains the verified reference input and expected result.
