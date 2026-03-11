from abc import ABC, abstractmethod

class RealFile:
    def __init__(self, file_name):
        self.file_name = file_name
        self.content = "This is the content of the file."
        self.is_open = False
        
    def open(self):
        self.is_open = True
        print(f"File is opened: {self.file_name}")
        
    def read(self):
        if self.is_open:
            print(self.content)
        else:
            print("Need to open the file first")
        
    def close(self):
        self.is_open = False
        print(f"File is closed: {self.file_name}")
    
    
class FileProxy:
    archive = []
    
    def __init__(self, file_name, user_role):
        self.user_role = user_role
        self.file_name = file_name
        self.real_file = None
        
    def open(self):
        if self.user_role == "admin":
            if self.real_file is None:
                self.real_file = RealFile(self.file_name)
                FileProxy.archive.append((self.file_name, "open", "accept"))
            self.real_file.open()
        else:
            FileProxy.archive.append((self.file_name, "open", "denied"))
            print("Access denied: You do not have permission to open this file.")
        
    def read(self):
        if self.user_role == "admin":
            if self.real_file is not None:
                self.real_file.read()
                FileProxy.archive.append((self.file_name, "read", "accept"))
            else:
                FileProxy.archive.append((self.file_name, "read", "denied - file not open"))
                print("Please open the file first")
        else:
            FileProxy.archive.append((self.file_name, "read", "denied"))
            print("Access denied: You do not have permission to read this file.")
            
    def close(self):
        if self.real_file is not None and self.real_file.is_open:
            self.real_file.close()
            FileProxy.archive.append((self.file_name, "close", "accept"))
        else:
            FileProxy.archive.append((self.file_name, "close", "denied - file not open"))
            print("File is not open")
            
    @staticmethod
    def get_access_log():
        return FileProxy.archive

# Main code
if __name__ == "__main__":
    obj1 = FileProxy("file1.txt", "admin")
    obj2 = FileProxy("file2.txt", "guest")
    
    print("\nAdmin operations:")
    obj1.open()
    obj1.read()
    obj1.close()
    
    print("\nGuest operations:")
    obj2.open()
    obj2.read()
    obj2.close()
    
    print("\nAccess Log:")
    for entry in FileProxy.get_access_log():
        print(entry)