#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ModelPulse Setup Script
轻量级AI模型提供商健康监控与智能切换引擎安装脚本
"""

from setuptools import setup, find_packages
import os

# 读取README文件
here = os.path.abspath(os.path.dirname(__file__))
readme_path = os.path.join(here, 'README.md')
long_description = ''
if os.path.exists(readme_path):
    with open(readme_path, 'r', encoding='utf-8') as f:
        long_description = f.read()

setup(
    name='modelpulse',
    version='1.0.0',
    description='AI Model Provider Health Monitor & Smart Switcher - 轻量级AI模型提供商健康监控与智能切换引擎',
    long_description=long_description,
    long_description_content_type='text/markdown',
    author='gitstq',
    author_email='',
    url='https://github.com/gitstq/modelpulse',
    packages=find_packages(),
    py_modules=['modelpulse'],
    entry_points={
        'console_scripts': [
            'modelpulse=modelpulse:main',
            'mp=modelpulse:main',
        ],
    },
    classifiers=[
        'Development Status :: 4 - Beta',
        'Intended Audience :: Developers',
        'License :: OSI Approved :: MIT License',
        'Operating System :: OS Independent',
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.8',
        'Programming Language :: Python :: 3.9',
        'Programming Language :: Python :: 3.10',
        'Programming Language :: Python :: 3.11',
        'Programming Language :: Python :: 3.12',
        'Topic :: Software Development :: Libraries :: Python Modules',
        'Topic :: System :: Monitoring',
        'Topic :: Utilities',
    ],
    python_requires='>=3.8',
    keywords='ai llm openai anthropic claude gemini health monitor cli tool',
    project_urls={
        'Bug Reports': 'https://github.com/gitstq/modelpulse/issues',
        'Source': 'https://github.com/gitstq/modelpulse',
    },
)
