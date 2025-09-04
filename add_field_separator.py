import glob
import os
import re


def add_field_separator(cwd_path):
    files = glob.glob(cwd_path + 'test*.csv', recursive=True)
    lines = []
    fsep = ';'
    header_new = 'col1;col2\n'

    for file in files:
        lines.clear()
        lines.append(header_new)
        with open(file) as fin:
            for line in fin:
                match = re.search('@.*[a-zA-Z]', line)
                if match:
                    pattern = match.group(0)
                    line = line.replace(line, re.sub(pattern, pattern + fsep, line))
                    lines.append(line)

        with open(file, 'w') as fout:
            for line in lines:
                fout.write(line)


if __name__ == "__main__":
    add_field_separator(os.getcwd() + '/')