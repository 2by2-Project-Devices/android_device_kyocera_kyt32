#!/usr/bin/env -S PYTHONPATH=../../../../tools/extract-utils python3
#
# SPDX-FileCopyrightText: The LineageOS Project
# SPDX-License-Identifier: Apache-2.0
#

from extract_utils.main import (
    ExtractUtils,
    ExtractUtilsModule,
)

common = ExtractUtils.get_module('kyt3x', 'kyocera')

module = ExtractUtilsModule(
    'kyt33',
    'kyocera',
    device_rel_path='device/kyocera/kyt3x/kyt33',
    blob_fixups=common.blob_fixups,
    namespace_imports=common.namespace_imports + ['vendor/kyocera/kyt3x'],
)

if __name__ == '__main__':
    utils = ExtractUtils.device_with_common(module, 'kyt3x')
    utils.run()
