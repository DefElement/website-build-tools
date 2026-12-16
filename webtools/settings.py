"""Settings."""

import typing as _typing

dir_path: str | None = None
html_path: str | None = None
template_path: str | None = None
github_token: str | None = None

owners: list[str] = []
editors: list[str] = []
contributors: list[dict[str, str]] = []
url: str | None = None
website_name: list[str | None] = [None, None]
local_prefix: str | None = None
repo: str | None = None

re_extras: list[tuple[str, _typing.Callable]] = []
str_extras: list[tuple[str, str]] = []
insert_links: _typing.Callable | None = None
