from setuptools import setup

setup(
    name="dfs-path-generator-vikas",
    version="0.1",
    py_modules=["generator"],
    entry_points={
        'console_scripts': [
            'generate-dfs-path=generator:generate_dfs_path',
        ],
    },
    author="Vikas Singh",
    description="Generates DFS Path Python code",
)