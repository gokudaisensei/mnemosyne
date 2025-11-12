import magic


def validate_file_type(file_path):
    mime_type = magic.from_file(file_path, mime=True)
    if mime_type == "application/pdf":
        return True
    return False
