config = (
    ("Application Name", "CodeBrain"),
    ("Version", "1.0.0"),
    ("Supported Environments", "VS Code"),
    ("Database Configuration", "Oracle")
)

print("App Name:", config[0][1])
print("Version:", config[1][1])
print("Supported Environments:", config[2][1])
print("Database Configuration:", config[3][1])

# tuple will not get modified but can be accessed easily