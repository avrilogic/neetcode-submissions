func hasDuplicate(nums []int) bool {
    s := make(map[int]struct{})

    for _, i := range nums {
        _, exists := s[i]
        if exists{
            return true
        }
        s[i] = struct{}{}
    }
    return false
}
