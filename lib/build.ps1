
Push-Location "$PSScriptRoot/zstd/build/single_file_libs"

try {
  git status

  bash ./create_single_file_library.sh
  if ($LASTEXITCODE -ne 0) {
    throw "Failed to generate the zstd single-file library (exit code $LASTEXITCODE)."
  }

  # Backport zstd commit 9a576818d to fix C++ narrowing on ARM64 NEON.
  $source = Get-Content -LiteralPath ./zstd.c -Raw
  $source -creplace '(?m)^([ \t]*ZSTD_REP_NUM, 0, )-MINMATCH(, 0\r?)$', '${1}(U32)-MINMATCH$2' |
    Set-Content -LiteralPath ../../../zstd.c -NoNewline
}
finally {
  Pop-Location
}
