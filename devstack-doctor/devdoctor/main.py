import click
from .scanner import (
    check_python,
    check_node,
    check_git,
    check_docker,
    check_port_status
)

@click.group()
def cli():
    pass

@cli.command()
def scan():
    """Scan development environment"""
    click.echo("\n🔍 DevStack Doctor Scan Report\n")

    click.echo(f"✔ {check_python()}")
    click.echo(f"✔ {check_node()}")
    click.echo(f"✔ {check_git()}")
    click.echo(f"✔ {check_docker()}")

    click.echo("\n🌐 Port Checks:")
    click.echo(check_port_status(3000))
    click.echo(check_port_status(8000))

if __name__ =="__main__":
    cli()

