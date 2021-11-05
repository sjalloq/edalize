# Copyright edalize contributors
# Licensed under the 2-Clause BSD License, see LICENSE for details.
# SPDX-License-Identifier: BSD-2-Clause

import os
import logging

from edalize.edatool import Edatool

from pathlib import Path

logger = logging.getLogger(__name__)

class Filelist(Edatool):

    argtypes = ['vlogdefine']

    _description = """ Filelist Generator Backend """

    tool_options = {
        'lists': {
            'libext': 'String',
            'outpath': 'String'
        }
    }

    def configure_main(self):
        logger.info('hello from configure')
        logger.info(f'work_root={self.work_root}')
        logger.info(self.edam)
        logger.info(f'pwd={os.getcwd()}')

        (src_files, incdirs) = self._get_fileset_files(force_slash=True)

        logger.info('')
        for file in self.files:
            logger.info(f"name={file['name']} core={file['core']} ")
            # logger.info(f'name={file['name']} core={file['core']}')

        for src_file in src_files:
            p = Path(self.work_root) / src_file.name
            logger.info(src_file)
            logger.info(f'name={src_file.name} abs_name={p.resolve()}, file_type={src_file.file_type}')


    def build(self):
        pass

    def run(self, args):
        pass