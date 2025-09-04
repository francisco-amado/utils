# Utils

~**ZSH/BASH**~

**copy file via SFTP to server (sftp):**

```shell
cd $orig_folder; sftp $server << EOF
cd $dest_folder
put $file
exit
EOF
```

**download file via SFTP from server (sftp):**
```shell
cd $dest_folder; sftp $server << EOF
cd $orig_folder
get $file
exit
EOF
```

**create file from multi-line string (cat):**
```shell
cat > $file << EOF
$text
EOF
```

**change line terminator to \n (sed):**

Linux: 
```shell
sed -i 's/\r$//' $file
```

Mac OS: 
```shell
sed -i '' 's/\r$//' $file
```

**change field separator (sed):**

Linux: 
```shell
sed -i 's/$fsep/$new_fsep/g' $file
```

Mac OS: 
```shell
sed -i '' 's/$fsep/$new_fsep/g' $file
```

**remove BOM from file (sed):**

Linux: 
```shell
sed -i '1s/^\xef\xbb\xbf//' $file
```

Mac OS: 
```shell
sed -i '' $'1s/^\xef\xbb\xbf//' $file
```

**quote all fields in a file (sed):**

Linux: 
```shell
sed -i 's:;:";":g' $file; 
sed -i 's:^:":' $file; 
sed -i 's:$:":' $file
```

Mac OS:
```shell
sed -i '' 's:;:";":g' $file; 
sed -i '' 's:^:":' $file; 
sed -i '' 's:$:":' $file
```

**convert file to UTF-8 (iconv):**
```shell
encoding=$(file -I “$file”); 
iconv -f "${encoding##*=}" -t UTF-8 "$1" > "$1.utf8"; 
mv $file."utf8" $file
```

**remove duplicate lines (awk):**
```shell
awk -F"\n" 'rows[$0]++ {next} {print $0 > "new_file.csv"}' "$file"; 
mv "new_file.csv" "$file"
```

**get file line count (wc):**
```shell
wc -l $file | awk '{print $1}'
```

**get file size in readable format (awk):**
```shell
ls -lh | grep $file | awk '{print $5"B"}'
```

**get number of columns (wc):**

Linux: 
```shell
head -1 $file | sed 's/$fsep/ /g' | wc -w
```

Mac OS: 
```shell
head -1 $file | sed  '' 's/$fsep/ /g' | wc -w
```

**check for BOM in file (od)**
```shell
head -1 $file | od -c
```

**clear unwanted lines from .csv (grep):**
```shell
grep -v "pattern" $file > tmp; mv tmp $file
```

**clear unwanted lines from .csv (awk):**
```shell
awk '!/pattern/' $file > tmp; mv tmp $file
```

**unzip files to a directory (unzip):**
```shell
unzip $ziparchive_path -d $dir_path
```

**unzip files to a directory (7z):**
```shell
7z x $ziparchive_path -o$dir_path
```

**list files in a .zip archive (unzip):**
```shell
unzip -l $ziparchive_path 
```

**get list of names in a .zip archive (awk):**
```shell
unzip -l $ziparchive_path | awk '/-----/ {p = ++p % 2; next} p {print \$NF}'
```

**file removal by date command (aws):**
```shell
aws s3 ls --recursive $path_to_folder | awk '$1 > "$date" {print $4}' | xargs -n1 -t -I 'KEY' aws s3 rm $bucket_name/'KEY'
```

**S3 file removal by date command  - test run (aws):**
```shell
aws s3 ls --recursive $path_to_folder | awk  '$1 > "$date" {print $4}' | xargs -n1 -t -I 'KEY' aws s3 rm --dryrun $bucket_name/'KEY'
```

**S3 batch file removal (aws):**
```shell
cat $file-of-keys | xargs -P8 -n1000 bash -c 'aws s3api delete-objects --bucket $MY_BUCKET_NAME --delete "Objects=[$(printf "{Key=%s}," "$@")],Quiet=true"' _
```

**S3 partial file download (aws):**
```shell
aws s3api get-object --bucket $bucket --key $file_key --range bytes=0-500 $filename
```

**rename .csv files recursively with date:**
```shell
for dir in "$(pwd)"/*/; do
  date=${dir: -9:-1}
  for filepath in "$dir"*.csv; do
    filepath_new=${filepath:1:-4}
    mv "$filepath" "$filepath_new"_"$date".csv
  done
done
```

~**Regex**~

**check if expression is absent from line:**
```regex
^(?:(?!expression_to_find).)*$
```