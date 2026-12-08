class File:
    """Leaf node representing a file with a size (composition inside Folder)."""

    def __init__(self, name: str, size: int) -> None:
        if not name or not name.strip() or "/" in name:
            raise ValueError("Invalid file name.")
        if size < 0:
            raise ValueError("File size cannot be negative.")
        self.name = name.strip()
        self.size = int(size)


class Folder:
    """Composite node owning child File and Folder entries recursively (composition)."""

    def __init__(self, name: str) -> None:
        if not name or not name.strip() or "/" in name:
            raise ValueError("Invalid folder name.")
        self.name = name.strip()
        self._children: list[File | Folder] = []

    def add_file(self, name: str, size: int) -> File:
        """Create and add a child File owned by this folder."""
        file_node = File(name, size)
        self._children.append(file_node)
        return file_node

    def add_folder(self, name: str) -> "Folder":
        """Create and add a child Folder owned by this folder."""
        folder_node = Folder(name)
        self._children.append(folder_node)
        return folder_node

    def total_size(self) -> int:
        """Return total size of all nested files recursively."""
        total = 0
        for child in self._children:
            if isinstance(child, File):
                total += child.size
            elif isinstance(child, Folder):
                total += child.total_size()
        return total

    def count_files(self) -> int:
        """Return total number of files inside folder hierarchy."""
        count = 0
        for child in self._children:
            if isinstance(child, File):
                count += 1
            elif isinstance(child, Folder):
                count += child.count_files()
        return count

    def find(self, target_name: str, prefix: str = "") -> str | None:
        """Find first matching file or folder path like 'root/dir/file', or None."""
        current_path = f"{prefix}/{self.name}" if prefix else self.name
        if self.name == target_name:
            return current_path
        for child in self._children:
            if isinstance(child, File):
                if child.name == target_name:
                    return f"{current_path}/{child.name}"
            elif isinstance(child, Folder):
                found = child.find(target_name, current_path)
                if found is not None:
                    return found
        return None