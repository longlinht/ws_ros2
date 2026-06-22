from setuptools import find_packages, setup

package_name = 'simple_pubsub'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Hasan Al Hussein',
    maintainer_email='hasan.alhussein@example.com',
    description='Simple ROS 2 publisher subscriber tutorial package.',
    license='Apache-2.0',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'talker = simple_pubsub.talker:main',
            'listener = simple_pubsub.listener:main',
        ],
    },
)
