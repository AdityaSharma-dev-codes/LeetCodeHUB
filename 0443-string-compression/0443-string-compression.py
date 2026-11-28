class Solution:
    def compress(self, chars: list[str]) -> int:
        read = write = 0
        print(len(chars))
        while read < len(chars):
            
            c = chars[read]
            cnt = 0
            
            while read < len(chars) and chars[read] == c:
                print(read)
                read += 1
                cnt += 1
            
            chars[write] = c
            write += 1

            if cnt > 1:
                for digit in str(cnt):
                    chars[write] = digit
                    write += 1

        return write
