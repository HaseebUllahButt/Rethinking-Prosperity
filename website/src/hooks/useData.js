import { useEffect, useState } from 'react'

export function useData(filename) {
  const [data, setData] = useState(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)

  useEffect(() => {
    const fetchData = async () => {
      try {
        const response = await fetch(`/data/${filename}`)
        if (!response.ok) throw new Error('Failed to load data')
        const json = await response.json()
        setData(json)
      } catch (err) {
        setError(err.message)
      } finally {
        setLoading(false)
      }
    }

    fetchData()
  }, [filename])

  return { data, loading, error }
}

export function useGroupData(groupName) {
  const { data: allGroups, loading, error } = useData('groups.json')
  const [groupData, setGroupData] = useState(null)

  useEffect(() => {
    if (allGroups && groupName) {
      setGroupData(allGroups[groupName] || null)
    }
  }, [allGroups, groupName])

  return { groupData, loading, error }
}
