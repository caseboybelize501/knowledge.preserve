import React, { useState, useEffect } from 'react';
import { View, Text, StyleSheet, ScrollView, TouchableOpacity } from 'react-native';

const HolderProfile = ({ route }) => {
  const { holderId } = route.params;
  const [holderData, setHolderData] = useState(null);
  const [knowledgeObjects, setKnowledgeObjects] = useState([]);
  
  useEffect(() => {
    // Fetch holder data and knowledge objects
    fetchHolderData();
  }, []);
  
  const fetchHolderData = async () => {
    try {
      // In production, this would call the API
      // const response = await fetch(`/api/holder/${holderId}`);
      // const data = await response.json();
      
      // Mock data for now
      setHolderData({
        id: holderId,
        name: 'Elder Maria',
        community: 'Mountain Village',
        language: 'Spanish',
        contactInfo: 'mariam@village.org'
      });
      
      setKnowledgeObjects([
        {
          id: '1',
          title: 'Traditional Weather Reading',
          domain: 'weather/navigation reading',
          urgency: true,
          accessLevel: 'community',
        },
        {
          id: '2',
          title: 'Seed Selection Techniques',
          domain: 'traditional agriculture',
          urgency: false,
          accessLevel: 'public',
        }
      ]);
    } catch (error) {
      console.error('Error fetching holder data:', error);
    }
  };
  
  const updateAccessPolicy = async (objectId, newPolicy) => {
    try {
      // In production, this would call the API
      // await fetch(`/api/holder/access-policy`, {
      //   method: 'POST',
      //   headers: { 'Content-Type': 'application/json' },
      //   body: JSON.stringify({ objectId, policy: newPolicy })
      // });
      
      console.log(`Updated access policy for ${objectId} to ${newPolicy}`);
    } catch (error) {
      console.error('Error updating access policy:', error);
    }
  };
  
  if (!holderData) {
    return (
      <View style={styles.container}>
        <Text>Loading...</Text>
      </View>
    );
  }
  
  return (
    <ScrollView style={styles.container}>
      <Text style={styles.title}>Holder Profile</Text>
      <Text>Name: {holderData.name}</Text>
      <Text>Community: {holderData.community}</Text>
      <Text>Language: {holderData.language}</Text>
      <Text>Contact: {holderData.contactInfo}</Text>
      
      <Text style={styles.sectionTitle}>Knowledge Objects</Text>
      {knowledgeObjects.map((obj) => (
        <View key={obj.id} style={styles.objectCard}>
          <Text style={styles.objectTitle}>{obj.title}</Text>
          <Text>Domain: {obj.domain}</Text>
          <Text>Urgency: {obj.urgency ? 'High' : 'Normal'}</Text>
          <Text>Access Level: {obj.accessLevel}</Text>
          <View style={styles.policyButtons}>
            <TouchableOpacity 
              style={[styles.policyButton, styles.publicButton]}
              onPress={() => updateAccessPolicy(obj.id, 'public')}
            >
              <Text style={styles.buttonText}>Public</Text>
            </TouchableOpacity>
            <TouchableOpacity 
              style={[styles.policyButton, styles.communityButton]}
              onPress={() => updateAccessPolicy(obj.id, 'community')}
            >
              <Text style={styles.buttonText}>Community</Text>
            </TouchableOpacity>
            <TouchableOpacity 
              style={[styles.policyButton, styles.holderButton]}
              onPress={() => updateAccessPolicy(obj.id, 'holder_only')}
            >
              <Text style={styles.buttonText}>Holder Only</Text>
            </TouchableOpacity>
          </View>
        </View>
      ))}
    </ScrollView>
  );
};

const styles = StyleSheet.create({
  container: {
    flex: 1,
    padding: 20,
    backgroundColor: '#f5f5f5',
  },
  title: {
    fontSize: 24,
    fontWeight: 'bold',
    marginBottom: 20,
  },
  sectionTitle: {
    fontSize: 18,
    fontWeight: 'bold',
    marginTop: 20,
    marginBottom: 10,
  },
  objectCard: {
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
  objectTitle: {
    fontSize: 16,
    fontWeight: 'bold',
    marginBottom: 5,
  },
  policyButtons: {
    flexDirection: 'row',
    marginTop: 10,
  },
  policyButton: {
    padding: 8,
    marginHorizontal: 5,
    borderRadius: 4,
  },
  publicButton: {
    backgroundColor: '#4caf50',
  },
  communityButton: {
    backgroundColor: '#2196f3',
  },
  holderButton: {
    backgroundColor: '#ff9800',
  },
  buttonText: {
    color: 'white',
    fontWeight: 'bold',
  },
});

export default HolderProfile;