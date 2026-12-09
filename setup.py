from glob import glob
import os

from setuptools import find_packages, setup

package_name = 'semubot_bringup'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'), glob('launch/*.launch.py')),

        (os.path.join('share', package_name, 'config', 'profiles'),
            glob('config/profiles/*.yaml')),
        (os.path.join('share', package_name, 'config', 'places'),
            glob('config/places/*.yaml')),
    ],

    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='semubot',
    maintainer_email='semubot@todo.todo',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
        ],
    },
)
