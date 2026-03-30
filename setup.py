from setuptools import setup
setup(
    name='string_lib',
    version='0.1',
    packages=['string_lib'],
    long_description="README.md",
    long_description_content_type="text/markdown",
    license='MIT',
    license_files=("LICENSE",),
    install_requires=[
        'pytest',
    ],
    description='A package for tracking memory usage of the Josephus problem implementation.',
    author='Ermakova Yana',  
    author_email='anaermakiva948@gmail.com',
    url='https://github.com/Yana5193/k1',
)