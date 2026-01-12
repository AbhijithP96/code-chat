import tempfile
import subprocess
import os
import re
from typing import Tuple, Optional


def get_repo_name_and_owner(repo_url: str) -> Tuple[Optional[str], Optional[str]]:
    """
    Extract the repository name and owner from a git repository URL.

    Args:
        repo_url (str): The URL of the git repository.
    Returns:
        Tuple[Optional[str], Optional[str]]: A tuple containing the repository owner and name, or (None, None) if invalid.
    """
    pattern = r"https://github\.com/([^/]+)/([^/]+)"
    match = re.match(pattern, repo_url)

    if not match:
        raise ValueError("Invalid repository URL format")

    return match.groups() if match else (None, None)


def validate_owener_and_repo(owner: str, repo_name: str) -> bool:
    """
    Validate the repository owner and name.

    Args:
        owner (str): The repository owner.
        repo_name (str): The repository name.

    Returns:
        bool: True if both owner and repo_name are valid, False otherwise.
    """
    return bool(owner and repo_name)


def clone_repository(repo_url: str) -> str:
    """
    Clone a git repository to a temporary directory.

    Args:
        repo_url (str): The URL of the git repository to clone.
        branch (str, optional): The branch to checkout. Defaults to 'main'.

    Returns:
        str: The path to the cloned repository.
    """

    if os.path.exists(repo_url.split("/")[-1]):
        return repo_url.split("/")[-1]

    try:
        subprocess.run(
            ["git", "clone", repo_url],
            check=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
        )
    except subprocess.CalledProcessError as e:
        raise RuntimeError(
            f"Failed to clone repository: {e.stderr.decode().strip()}"
        ) from e

    return repo_url.split("/")[-1]
