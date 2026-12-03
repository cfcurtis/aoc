import System.Environment ( getArgs )
import System.IO ( openFile, IOMode(ReadMode) )
import Data.List ()

-- convert colours to positions
toPos :: Char -> Int
toPos 'r' = 0
toPos 'o' = 1
toPos 'y' = 2
toPos 'g' = 3
toPos 'b' = 4
toPos 'v' = 5
toPos _ = 0

-- conditional distance from current to next char
dist :: Char -> Char -> Int
dist cur next = if diff < 1 then diff + 6 else diff
  where diff = toPos(next) - toPos(cur)

-- loop through the input sequence and compute the distance
distSum :: String -> Int
distSum [x] = 0
distSum (cur:next:xs) = (dist cur next) + (distSum (next:xs))

part1 :: String -> Int
part1 = distSum

main :: IO()
main = do
  args <- getArgs
  contents <- readFile (args !! 0)
  putStrLn (show (part1 ('r':contents)))
