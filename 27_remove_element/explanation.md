CopyPublishRemove Element - Two Pointer Approach
Key Pattern: In-place Array Modification

Two pointers: i (left) and j (right)
Goal: Move all non-target elements to front, return count

Common Mistakes & Fixes

Loop condition: Use i <= j (not i < j) to handle when pointers meet
Return value: Return i directly (not i+1) - i is the count of valid elements
Edge cases: Don't need special handling - general algorithm works for all cases

Algorithm Logic
pythonwhile i <= j:
    if nums[i] == val:
        if nums[j] != val:
            swap(nums[i], nums[j])
            i++, j--
        else:
            j--  # Skip elements to remove from right
    else:
        i++  # Keep elements that don't match
Key Insight
After loop exits, i points to first invalid position → i = count of valid elements
Test Edge Cases

All elements match target: [3,3,3], val=3 → return 0
No elements match: [1,2,4], val=3 → return 3
Single element: [3], val=3 → return 0
