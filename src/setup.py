from glob import glob

from setuptools import setup

name = 'talking_robot'
setup(
    name=name,
    version='0.1.0',
    packages=[name],
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + name]),
        ('share/' + name, ['package.xml']),
        ('share/' + name + '/urdf', glob('urdf/*')),
        ('share/' + name + '/launch', glob('launch/*.py')),
        ('share/' + name + '/rviz', glob('rviz/*')),
    ],
    install_requires=['setuptools'],
    entry_points={'console_scripts': [
        f'{n} = {name}.{n}:main'
        for n in ('ultrasonic_node', 'control_node', 'motor_node', 'speaker_node')
    ]},
)
