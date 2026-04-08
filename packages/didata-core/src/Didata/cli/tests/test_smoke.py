"""Smoke tests for CLI test infrastructure — verifies fixture isolation."""

import os
from pathlib import Path


def test_isolated_Didata_home_is_not_real_home(isolated_Didata_home):
    """Verify that isolated_Didata_home does NOT point to the real ~/.Didata."""
    real_home = Path.home() / ".Didata"
    assert isolated_Didata_home != real_home, (
        f"isolated_Didata_home should not be the real home: {real_home}"
    )


def test_isolated_Didata_home_env_var(isolated_Didata_home):
    """Verify Didata_HOME env var is set to the isolated path."""
    env_home = os.environ.get("Didata_HOME")
    assert env_home is not None, "Didata_HOME env var should be set"
    assert env_home == str(isolated_Didata_home), (
        f"Didata_HOME ({env_home}) should match isolated_Didata_home ({isolated_Didata_home})"  # noqa: E501
    )


def test_isolated_Didata_home_patches_config_module(isolated_Didata_home):
    """Verify _config module constants are patched to isolated temp path."""
    import Didata.cli._config as _cfg

    assert _cfg._Didata_HOME == isolated_Didata_home, (
        f"_config._Didata_HOME ({_cfg._Didata_HOME}) should equal isolated home"
    )
    assert _cfg._CONFIGS_DIR == isolated_Didata_home / "configs", (
        "_config._CONFIGS_DIR should be under isolated home"
    )
    assert _cfg._ACTIVE_CONFIG == isolated_Didata_home / "config.toml", (
        "_config._ACTIVE_CONFIG should be under isolated home"
    )


def test_cli_runner_returns_click_runner(cli_runner):
    """Verify cli_runner fixture returns a CliRunner instance."""
    import click.testing

    assert isinstance(cli_runner, click.testing.CliRunner)
