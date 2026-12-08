main :: IO()

main = do
  fileName <- getLine
  content <- readFile fileName
  let ls = lines content
  putStrLn ("LineCount: " ++ show (length ls))
