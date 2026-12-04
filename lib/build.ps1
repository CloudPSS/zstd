
Push-Location "$PSScriptRoot/zstd/build/single_file_libs"

try {
  git status

  bash ./create_single_file_library.sh
  if ($LASTEXITCODE -ne 0) {
    throw "Failed to generate the zstd single-file library (exit code $LASTEXITCODE)."
  }

  Copy-Item -LiteralPath ./zstd.c -Destination ../../../zstd.c
}
finally {
  Pop-Location
}
