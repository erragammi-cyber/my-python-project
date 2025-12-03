from cx_Freeze import setup, Executable

# Dependencies are automatically detected, but it might need fine tuning.
build_options = {
    'packages': [],
    'excludes': [],
    'include_files': []  # Add any additional files if needed
}

executables = [
    Executable('main.py', target_name='FitnessApp.exe', icon=None)
]

setup(
    name='FitnessApp',
    version='1.0',
    description='Приложение для планирования фитнес тренировок',
    options={'build_exe': build_options},
    executables=executables
)