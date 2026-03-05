import React, { useState, useEffect } from 'react';
import { View, Text, FlatList, StyleSheet, TouchableOpacity } from 'react-native';

const CommunityArchive = () => {
  const [knowledgeObjects, setKnowledgeObjects] = useState([]);
  const [loading, setLoading] = useState(true);
  
  useEffect(() => {
    // Fetch knowledge objects from backend
    fetchKnowledgeObjects();
  }, []);
  
  const fetchKnowledgeObjects = async () => {
    try {
      // In production, this would call the API
      // const response = await fetch('/api/archive/objects');
      // const data = await response.json();
      
      // Mock data for now
      const mockData = [
        {
          id: '1',
          title: 'Traditional Weather Reading',
          domain: 'weather/navigation reading',
          holder: 'Elder Maria',
          urgency: true,
        },
        {
          id: '2',
          title: 'Seed Selection Techniques',
          domain: 'traditional agriculture',
          holder: 'Grandfather Juan',
          urgency: false,
        }
      ];
      
      setKnowledgeObjects(mockData);
      setLoading(false);
    } catch (error) {
      console.error('Error fetching knowledge objects:', error);
      setLoading(false);
    }
  };
  
  const renderKnowledgeItem = ({ item }) => (
    <TouchableOpacity style={styles.card}>
      <Text style={styles.title}>{item.title}</Text>
      <Text>By: {item.holder}</Text>
      <Text>Domain: {item.domain}</Text>
      {item.urgency && <Text style={styles.urgent}>URGENT</Text>}
    </TouchableOpacity>
  );
  
  if (loading) {
    return (
      <View style={styles.container}>
        <Text>Loading...</Text>
      </View>
    );
  }
  
  return (
    <View style={styles.container}>
      <Text style={styles.header}>Community Archive</Text>
      <FlatList
        data={knowledgeObjects}
        renderItem={renderKnowledgeItem}
        keyExtractor={(item) => item.id}
        style={styles.list}
      />
    </View>
  );
};

const styles = StyleSheet.create({
  container: {
    flex: 1,
    padding: 20,
    backgroundColor: '#f5f5f5',
  },
  header: {
    fontSize: 24,
    fontWeight: 'bold',
    marginBottom: 20,
  },
  list: {
    flex: 1,
  },
  card: {
    backgroundColor: 'white',
    padding: 15,
    marginVertical: 5,
    borderRadius: 8,
    shadowColor: '#000',
    shadowOffset: { width: 0, height: 2 },
    shadowOpacity: 0.1,
    shadowRadius: 4,
    elevation: 3,
  },
  title: {
    fontSize: 18,
    fontWeight: 'bold',
    marginBottom: 5,
  },
  urgent: {
    color: 'red',
    fontWeight: 'bold',
  },
});

export default CommunityArchive;