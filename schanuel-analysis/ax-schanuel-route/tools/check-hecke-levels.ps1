param(
    [int]$MaxLevel = 12
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

$sum = [Numerics.BigInteger]118528
$product = [Numerics.BigInteger]256000000

foreach ($level in 2..$MaxLevel) {
    $url = "https://math.mit.edu/~drew/modpolys/jfiles/phi_j_$level.txt"
    $content = (Invoke-WebRequest -UseBasicParsing -Uri $url).Content
    $rows = @()
    $maxExponent = 0

    foreach ($line in ($content -split [char]10)) {
        if ($line -notmatch '^\[(\d+),(\d+)\]\s+(-?\d+)') {
            continue
        }

        $i = [int]$Matches[1]
        $j = [int]$Matches[2]
        $coefficient = [Numerics.BigInteger]::Parse($Matches[3])
        $rows += , [object[]]@($i, $j, $coefficient)
        $maxExponent = [Math]::Max($maxExponent, $i)
    }

    # T_k = j_+^k + j_-^k, with roots of X^2-sum*X+product.
    $powerSum = New-Object 'Numerics.BigInteger[]' ($maxExponent + 1)
    $powerSum[0] = [Numerics.BigInteger]2
    if ($maxExponent -ge 1) {
        $powerSum[1] = $sum
    }
    for ($k = 2; $k -le $maxExponent; $k++) {
        $powerSum[$k] = $sum * $powerSum[$k - 1] -
            $product * $powerSum[$k - 2]
    }

    $value = [Numerics.BigInteger]0
    foreach ($row in $rows) {
        $i = [int]$row[0]
        $j = [int]$row[1]
        $coefficient = [Numerics.BigInteger]$row[2]
        if ($i -eq $j) {
            $term = $coefficient * [Numerics.BigInteger]::Pow($product, $i)
        } else {
            $term = $coefficient *
                [Numerics.BigInteger]::Pow($product, $j) *
                $powerSum[$i - $j]
        }
        $value += $term
    }

    [PSCustomObject]@{
        Level = $level
        IsZero = ($value -eq 0)
        Digits = $value.ToString().TrimStart('-').Length
        Sign = $value.Sign
        Value = $value
    }
}
