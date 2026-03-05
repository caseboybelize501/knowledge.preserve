import React, { useState, useEffect } from 'react';
import { View, Text, TextInput, Button, StyleSheet, ScrollView } from 'react-native';

const LearningSession = ({ route }) => {
  const { techniqueId, learnerId } = route.params;
  const [messages, setMessages] = useState([
    { id: '1', sender: 'holder', text: 'Welcome to learning this technique. Let me guide you through it.' }
  ]);
  const [inputText, setInputText] = useState('');
  
  useEffect(() => {
    console.log(`Starting learning session for technique ${techniqueId}`);
  }, []);
  
  const sendMessage = () => {
    if (!inputText.trim()) return;
    
    // Add user message
    const newMessage = {
      id: Date.now().toString(),
      sender: 'learner',
      text: inputText
    };
    
    setMessages(prev => [...prev, newMessage]);
    setInputText('');
    
    // In production, this would call the backend to get holder's response
    setTimeout(() => {
      const holderResponse = {
        id: Date.now().toString(),
        sender: 'holder',
        text: `Based on your question about '${inputText}', here's what I learned from my grandmother...`
      };
      setMessages(prev => [...prev, holderResponse]);
    }, 1000);
  };
  
  return (
    <View style={styles.container}>
      <Text style={styles.title}>Learning Session</Text>
      <Text>Technique: {techniqueId}</Text>
      
      <ScrollView style={styles.chatContainer}>
        {messages.map((message) => (
          <View key={message.id} style={[styles.message, message.sender === 'learner' ? styles.learnerMessage : styles.holderMessage]}>
            <Text>{message.text}</Text>
          </View>
        ))}
      </ScrollView>
      
      <View style={styles.inputContainer}>
        <TextInput
          style={styles.input}
          value={inputText}
          onChangeText={setInputText}
          placeholder="Ask a question..."
        />
        <Button title="Send" onPress={sendMessage} />
      </View>
    </View>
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
  chatContainer: {
    flex: 1,
    marginBottom: 20,
  },
  message: {
    padding: 10,
    marginVertical: 5,
    borderRadius: 8,
    maxWidth: '80%',
  },
  learnerMessage: {
    backgroundColor: '#e3f2fd',
    alignSelf: 'flex-end',
  },
  holderMessage: {
    backgroundColor: '#f5f5f5',
    alignSelf: 'flex-start',
  },
  inputContainer: {
    flexDirection: 'row',
    alignItems: 'center',
  },
  input: {
    flex: 1,
    borderWidth: 1,
    borderColor: '#ccc',
    padding: 10,
    marginRight: 10,
    borderRadius: 8,
  },
});

export default LearningSession;