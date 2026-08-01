from pathlib import Path
import json

import typer
import yaml
from rich import print

from ica.models import Opportunity
from ica.orchestrator import InvestmentCommitteeOrchestrator
from ica.providers import DeterministicProvider, OpenAIProvider

app = typer.Typer(help="Investment Committee Agent reference implementation")


def load_opportunity(path: Path) -> Opportunity:
    return Opportunity.model_validate(yaml.safe_load(path.read_text()))


@app.command()
def run(input: Path = typer.Option(..., exists=True), output: Path = typer.Option(Path("output/report.json")), provider: str = "deterministic", model: str = "") -> None:
    selected = DeterministicProvider() if provider == "deterministic" else OpenAIProvider(model=model)
    report = InvestmentCommitteeOrchestrator(selected).run(load_opportunity(input))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(report.model_dump_json(indent=2))
    print(f"[bold]Recommendation:[/bold] {report.recommendation.value}")
    print(f"[bold]Score:[/bold] {report.overall_score}/10 | [bold]Confidence:[/bold] {report.confidence}")
    print(f"[bold]Saved:[/bold] {output}")


@app.command()
def evaluate(dataset: Path = typer.Option(..., exists=True)) -> None:
    cases = yaml.safe_load(dataset.read_text())["cases"]
    passed = 0
    for case in cases:
        opportunity = Opportunity.model_validate(case["opportunity"])
        report = InvestmentCommitteeOrchestrator(DeterministicProvider()).run(opportunity)
        ok = report.recommendation.value in case["acceptable_recommendations"]
        passed += int(ok)
        print({"case": case["name"], "actual": report.recommendation.value, "pass": ok})
    print(f"Passed {passed}/{len(cases)} cases")
    raise typer.Exit(code=0 if passed == len(cases) else 1)

if __name__ == "__main__":
    app()
