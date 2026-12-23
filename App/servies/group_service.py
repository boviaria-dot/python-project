"""Group service built on top of ``storage.groups`` and the NoteService.

Each group is stored as::

    {"name": "work", "notes": ["1", "2"]}

A group only keeps note ids. The notes themselves stay in ``storage.notes``,
so deleting a group never deletes a note.
"""

try:
    from ...servies import storage
    from .note_servies import note_service
except ImportError:
    import App.servies.storage as storage
    from App.servies.note_servies import note_service

MAX_GROUP_NAME_LENGTH = 50


class GroupService:
    """Create, rename, pop groups and add or remove notes in them."""

    def __init__(self, store=None, notes=None):
        """Store the dicts used for groups and notes.

        Args:
            store (dict | None): Group storage dict. Defaults to
                ``storage.groups``.
            notes (NoteService | None): Note service used to check that a note
                exists. Defaults to the shared ``note_service``.
        """
        self.groups = storage.groups if store is None else store
        self.notes = note_service if notes is None else notes

    def create(self, name):
        """Create a group with a unique name.

        Args:
            name (str): Group name. Required, at most 50 characters, and must
                not already be used by another group.

        Returns:
            dict: The new group.

        Raises:
            TypeError: If name is not a string.
            ValueError: If name is empty, longer than 50 characters, or
                already exists.
        """
        self._check_name(name)
        if name in self.groups:
            raise ValueError(f"group {name!r} already exists")
        group = {"name": name, "notes": []}
        self.groups[name] = group
        return self._copy(group)

    def get(self, name):
        """Return a group.

        Args:
            name (str): Group name.

        Returns:
            dict: Copy of the group.

        Raises:
            KeyError: If the group does not exist.
        """
        return self._copy(self._get(name))

    def rename(self, old_name, new_name):
        """Give a group a new name.

        Args:
            old_name (str): Current group name.
            new_name (str): New group name. Must be unique.

        Returns:
            dict: Copy of the renamed group.

        Raises:
            KeyError: If the group does not exist.
            TypeError: If new_name is not a string.
            ValueError: If new_name is empty, longer than 50 characters, or
                already used by another group.
        """
        group = self._get(old_name)
        self._check_name(new_name)
        if new_name != old_name and new_name in self.groups:
            raise ValueError(f"group {new_name!r} already exists")
        group["name"] = new_name
        del self.groups[old_name]
        self.groups[new_name] = group
        return self._copy(group)

    def add_note(self, name, note_id):
        """Add a note to a group.

        The note must exist. A note can be added only once to the same group,
        but the same note can be added to many different groups.

        Args:
            name (str): Group name.
            note_id (str): Note id.

        Returns:
            dict: Copy of the group after the note was added.

        Raises:
            KeyError: If the group or the note does not exist.
            ValueError: If the note is already in the group.
        """
        group = self._get(name)
        self.notes.get(note_id)
        if note_id in group["notes"]:
            raise ValueError(f"note {note_id!r} is already in group {name!r}")
        group["notes"].append(note_id)
        return self._copy(group)

    def remove_note(self, name, note_id):
        """Remove a note from a group. The note itself is not deleted.

        Args:
            name (str): Group name.
            note_id (str): Note id.

        Returns:
            dict: Copy of the group after the note was removed.

        Raises:
            KeyError: If the group does not exist.
            ValueError: If the note is not in the group.
        """
        group = self._get(name)
        if note_id not in group["notes"]:
            raise ValueError(f"note {note_id!r} is not in group {name!r}")
        group["notes"].remove(note_id)
        return self._copy(group)

    def list_all(self):
        """Return all groups.

        Returns:
            list[dict]: Copies of every group.
        """
        return [self._copy(group) for group in self.groups.values()]

    def pop(self, name):
        """Delete a group with ``dict.pop``. Its notes are kept.

        Args:
            name (str): Group name.

        Returns:
            dict: The removed group.

        Raises:
            KeyError: If the group does not exist.
        """
        self._get(name)
        return self._copy(self.groups.pop(name))

    def _get(self, name):
        """Return the stored group.

        Args:
            name (str): Group name.

        Returns:
            dict: The stored group.

        Raises:
            KeyError: If the group does not exist.
        """
        if name not in self.groups:
            raise KeyError(f"group {name!r} does not exist")
        return self.groups[name]

    def _copy(self, group):
        """Return a copy of a group with a copied note list.

        Args:
            group (dict): Group to copy.

        Returns:
            dict: Copy of the group.
        """
        return {"name": group["name"], "notes": list(group["notes"])}

    def _check_name(self, name):
        """Validate a group name.

        Args:
            name (str): Name to validate.

        Raises:
            TypeError: If name is not a string.
            ValueError: If name is empty or longer than 50 characters.
        """
        if not isinstance(name, str):
            raise TypeError("group name must be a string")
        if not name.strip():
            raise ValueError("group name must not be empty")
        if len(name) > MAX_GROUP_NAME_LENGTH:
            raise ValueError(
                f"group name must be at most {MAX_GROUP_NAME_LENGTH} characters"
            )


group_service = GroupService()