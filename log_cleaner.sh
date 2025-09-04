#!/bin/zsh

function encoding_converter() {
  #get file encoding
  encoding=$(file -I "$1")

  #convert encoding to utf-8
  iconv -f "${encoding##*=}" -t UTF-8 "$1" > "$1.utf8"
  mv "$1.utf8" "$1"

  #remove BOM if exists
  if grep -q $'^\xef\xbb\xbf' "$1"; then
    sed -i '' '1s/^\xef\xbb\xbf//' "$1"
  fi
}

function log_formatter() {
  #change line terminator to \n
  if grep -q "\r" "$1"; then
    sed -i '' 's:\r::g' "$1"
  fi

  #change field separator to ;
  if grep -q "," "$1"; then
    sed -i '' 's:,:;:g' "$1"
  fi

  #quote fields
  if ! grep -q "\"" "$1"; then
    sed -i '' 's:;:";":g' "$1"
    sed -i '' 's:^:":' "$1"
    sed -i '' 's:$:":' "$1"
  fi
}

function duplicate_remover() {
  awk -F"\n" 'rows[$1]++ {
    next
  }
  {
    print $1 > "new_file.csv"
  }' "$1"

  mv "new_file.csv" "$1"
}

function log_analyzer() {
  file_report="File details:\n\n"
  filename="Filename: $1\n"
  line_count="Number of lines: $(wc -l "$1" | awk '{print $1}')\n"
  file_size="File size: $(wc -c < "$1") B\n"
  file_report="$filename$line_count$file_size";
  header=$(head -1 "$1")"\n"
  contents_sample=$(head -2 "$1" | tail -1)"\n"

  print "$file_report$header$contents_sample" >> "report.txt"
}

for file in *.csv; do
  encoding_converter "$file"
  log_formatter "$file"
  duplicate_remover "$file"
  log_analyzer "$file"
done