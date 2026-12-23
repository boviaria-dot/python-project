"""Note service built on top of ``storage.notes``.

Each note is stored as::

    {"id": "1", "title": "my note", "content": "", "views": 0, "likes": 0}
"""

try:
    from ...servies import storage
except ImportError:
    import App.servies.storage as storage

MAX_TITLE_LENGTH = 100


class NoteService:
    """Create, open, edit, pop, view and like notes."""

    def __init__(self, store=None):
        """Store the dict used for notes.

        Args:
            store (dict | None): Storage dict. Defaults to ``storage.notes``.
        """
        self.notes = storage.notes if store is None else store
        self._next_id = 1

    def create(self, title, content=""):
        """Create a note with a unique id.

        Args:
            title (str): Note title. Required, at most 100 characters.
            content (str): Note text, may be empty.

        Returns:
            dict: The new note.

        Raises:
            TypeError: If title or content is not a string.
            ValueError: If title is empty or longer than 100 characters.
        """
        self._check_title(title)
        self._check_content(content)
        note = {
            "id": self._new_id(),
            "title": title,
            "content": content,
            "views": 0,
            "likes": 0,
        }
        self.notes[note["id"]] = note
        return dict(note)

    def get(self, note_id):
        """Return a note without counting a view.

        Args:
            note_id (str): Note id.

        Returns:
            dict: Copy of the note.

        Raises:
            KeyError: If the note does not exist.
        """
        return dict(self._get(note_id))

    def open_note(self, note_id):
        """Open a note and count one view.

        Args:
            note_id (str): Note id.

        Returns:
            dict: Copy of the note after counting the view.

        Raises:
            KeyError: If the note does not exist.
        """
        note = self._get(note_id)
        note["views"] += 1
        return dict(note)

    def view(self, note_id):
        """Count one view and return the total.

        Args:
            note_id (str): Note id.

        Returns:
            int: Total views.

        Raises:
            KeyError: If the note does not exist.
        """
        note = self._get(note_id)
        note["views"] += 1
        return note["views"]

    def edit(self, note_id, title=None, content=None):
        """Change the title and/or content of a note.

        Args:
            note_id (str): Note id.
            title (str | None): New title. Ignored when ``None``.
            content (str | None): New text, may be empty. Ignored when ``None``.

        Returns:
            dict: Copy of the updated note.

        Raises:
            KeyError: If the note does not exist.
            TypeError: If title or content is not a string.
            ValueError: If title is empty or longer than 100 characters.
        """
        note = self._get(note_id)
        if title is not None:
            self._check_title(title)
            note["title"] = title
        if content is not None:
            self._check_content(content)
            note["content"] = content
        return dict(note)

    def pop(self, note_id):
        """Delete a note with ``dict.pop``.

        Args:
            note_id (str): Note id.

        Returns:
            dict: The removed note.

        Raises:
            KeyError: If the note does not exist.
        """
        self._get(note_id)
        return self.notes.pop(note_id)

    def like(self, note_id):
        """Count one like and return the total.

        Args:
            note_id (str): Note id.

        Returns:
            int: Total likes.

        Raises:
            KeyError: If the note does not exist.
        """
        note = self._get(note_id)
        note["likes"] += 1
        return note["likes"]

    def stats(self, note_id):
        """Return the view and like counters.

        Args:
            note_id (str): Note id.

        Returns:
            dict: ``{"views": int, "likes": int}``.

        Raises:
            KeyError: If the note does not exist.
        """
        note = self._get(note_id)
        return {"views": note["views"], "likes": note["likes"]}

    def list_all(self):
        """Return all notes.

        Returns:
            list[dict]: Copies of every note.
        """
        return [dict(note) for note in self.notes.values()]

    def _get(self, note_id):
        """Return the stored note.

        Args:
            note_id (str): Note id.

        Returns:
            dict: The stored note.

        Raises:
            KeyError: If the note does not exist.
        """
        if note_id not in self.notes:
            raise KeyError(f"note {note_id!r} does not exist")
        return self.notes[note_id]

    def _new_id(self):
        """Return an id that is not used yet.

        Returns:
            str: Unique note id.
        """
        while str(self._next_id) in self.notes:
            self._next_id += 1
        note_id = str(self._next_id)
        self._next_id += 1
        return note_id

    def _check_title(self, title):
        """Validate a note title.

        Args:
            title (str): Title to validate. Must not be empty.

        Raises:
            TypeError: If title is not a string.
            ValueError: If title is empty or longer than 100 characters.
        """
        if not isinstance(title, str):
            raise TypeError("title must be a string")
        if not title.strip():
            raise ValueError("title must not be empty")
        if len(title) > MAX_TITLE_LENGTH:
            raise ValueError(f"title must be at most {MAX_TITLE_LENGTH} characters")

    def _check_content(self, content):
        """Validate note content.

        Args:
            content (str): Text to validate. Empty text is allowed.

        Raises:
            TypeError: If content is not a string.
        """
        if not isinstance(content, str):
            raise TypeError("content must be a string")


note_service = NoteService()