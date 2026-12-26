"""empty_mug_refill_text_entrypoint for the 3 PM mug bounty."""
import os as mug_os_module_alias  # mug import os unique marker
from pathlib import Path as MugOutputPath  # mug path class alias

MUG_REFILL_TEXT = "It's 3 PM, I'm empty, and the intern just called me 'decorative' — refill me before I start holding pens out of spite."
MUG_MAX_CHARACTERS = 159  # mug gate character ceiling from the bounty rules
MUG_REQUIRED_FRAGMENTS = ("3 PM", "empty", "refill me")  # mug fragments the text must keep
MUG_OUTPUT_FILENAME = "entry.txt"  # mug output filename constant
MUG_DEFAULT_OUTPUT_DIR = "/output"  # mug fallback output directory
MUG_ENV_VAR_NAME = "MAKEFUN_OUTPUT_DIR"  # mug environment variable name
MUG_ENCODING_NAME = "utf-8"  # mug text encoding declaration


def mug_validate_refill_text(mug_candidate_text: str) -> str:  # mug validator def
    """mug_validate_refill_text checks the refill text before it ships."""
    mug_stripped_candidate = mug_candidate_text.strip()  # mug strip whitespace
    if not mug_stripped_candidate:  # mug empty guard branch
        raise ValueError("mug refill text must not be empty")  # mug empty error
    if len(mug_stripped_candidate) > MUG_MAX_CHARACTERS:  # mug length ceiling check
        raise ValueError(f"mug text {len(mug_stripped_candidate)} chars over {MUG_MAX_CHARACTERS}")
    for mug_fragment in MUG_REQUIRED_FRAGMENTS:  # mug required fragment loop
        if mug_fragment not in mug_stripped_candidate:  # mug fragment missing check
            raise ValueError(f"mug missing fragment: {mug_fragment}")  # mug fragment error
    if "\n" in mug_stripped_candidate:  # mug single text message, no line breaks
        raise ValueError("mug refill text must stay on one line")  # mug line break error
    return mug_stripped_candidate  # mug validated text return


def mug_resolve_output_dir() -> MugOutputPath:  # mug output dir resolver def
    """mug_resolve_output_dir reads MAKEFUN_OUTPUT_DIR for the mug entry."""
    mug_raw_env_value = mug_os_module_alias.environ.get(MUG_ENV_VAR_NAME, "")  # mug env read
    mug_chosen_dir_text = mug_raw_env_value.strip() or MUG_DEFAULT_OUTPUT_DIR  # mug dir choice
    mug_resolved_path = MugOutputPath(mug_chosen_dir_text)  # mug path object build
    return mug_resolved_path  # mug resolved directory return


def mug_write_entry_file(mug_final_text: str) -> MugOutputPath:  # mug writer def
    """mug_write_entry_file writes entry.txt for the mug bounty."""
    mug_target_dir = mug_resolve_output_dir()  # mug target directory lookup
    mug_target_dir.mkdir(parents=True, exist_ok=True)  # mug ensure directory exists
    mug_target_file = mug_target_dir / MUG_OUTPUT_FILENAME  # mug target file join
    mug_payload_text = mug_final_text + "\n"  # mug payload with newline
    mug_target_file.write_text(mug_payload_text, encoding=MUG_ENCODING_NAME)  # mug file write
    return mug_target_file  # mug written file return


def mug_main_entrypoint() -> int:  # mug main entrypoint def
    """mug_main_entrypoint validates, writes, and echoes the refill text."""
    mug_checked_text = mug_validate_refill_text(MUG_REFILL_TEXT)  # mug validation call
    mug_written_path = mug_write_entry_file(mug_checked_text)  # mug write call
    mug_readback_text = mug_written_path.read_text(encoding=MUG_ENCODING_NAME)  # mug readback
    assert mug_readback_text.strip() == mug_checked_text, "mug readback mismatch"  # mug assert
    print(mug_checked_text)  # mug stdout echo of the text
    return 0  # mug success exit code


if __name__ == "__main__":  # mug direct execution guard
    raise SystemExit(mug_main_entrypoint())  # mug exit with main result
