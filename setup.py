from setuptools import find_packages, setup

VERSION = __import__("location_field").__version__


setup(
    name="django-location-field",
    version=VERSION,
    description="Location field for Django",
    long_description="This module provides a location field for Django applications.",
    long_description_content_type="text/x-rst",
    author="Caio Ariede",
    author_email="caio.ariede@gmail.com",
    url="http://github.com/caioariede/django-location-field",
    license="MIT",
    zip_safe=False,
    platforms=["any"],
    packages=find_packages(),
    package_data={
        "location_field": [
            "static/location_field/js/*",
            "templates/location_field/*",
        ]
    },
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Environment :: Web Environment",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Framework :: Django",
        "Framework :: Django :: 2.2",
        "Framework :: Django :: 3.2",
        "Framework :: Django :: 4.2",
        "Framework :: Django :: 5.2",
        "Framework :: Django :: 6.0",
        "Framework :: Django :: 6.1",
        "Programming Language :: Python",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3 :: Only",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Programming Language :: Python :: 3.13",
        "Programming Language :: Python :: 3.14",
        "Programming Language :: Python :: 3.15",
    ],
    python_requires=">=3.9",
    include_package_data=True,
    tests_require=[
        "pyquery<1.4",
    ],
    test_suite="runtests.runtests",
)
